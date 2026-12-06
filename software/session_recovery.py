"""Diagnóstico y archivo explícito de sesiones Steam interrumpidas.
No certifica cierre limpio ni autoriza extracción.
"""
import argparse
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from safe_eject import locked, inventory, select_disk, check_device
from steam_launcher import RUNTIME
from rcs_v03 import snapshot
from rcs_v031 import eligible, load
from session_identity import active

def classify(status):
    if status.get("state") != "RUNNING":
        raise ValueError("Solo se recuperan registros RUNNING")
    records = [status.get("runner"), status.get("child")]
    if any(active(record) for record in records if record is not None):
        raise ValueError("Proceso registrado todavía activo")
    return "LEGACY_OR_INCOMPLETE" if any(r is None for r in records) else "PROCESSES_NOT_FOUND"

def recover(root, archive=False):
    runtime = Path(os.environ["XDG_RUNTIME_DIR"])
    with locked(runtime / "rcs-monitor.lock"), locked(RUNTIME / "runner.lock"):
        request_path = RUNTIME / "request.json"
        request = json.loads(request_path.read_text())
        token = request["token"]
        if not re.fullmatch(r"[0-9a-f]{32}", token):
            raise ValueError("Token inválido")
        status_path = RUNTIME / (token + ".json")
        status = json.loads(status_path.read_text())
        evidence = classify(status)
        key = tuple(request["key"])
        mounted = snapshot().get(key)
        if mounted is None or mounted.resolve() != root.resolve():
            raise ValueError("Cartucho no coincide")
        if not eligible(key, mounted, load()):
            raise ValueError("Cartucho no autorizado")
        disk, part = select_disk(inventory(), key)
        check_device(disk)
        check_device(part)
        print(json.dumps({"state":"RECOVERY_REQUIRED","evidence":evidence,
                          "device":part["path"]}), flush=True)
        if not archive:
            return
        # Archivo persistente, sin inventar código de salida. Mantener solicitud
        # y bloqueo de expulsión hasta reinicio controlado del equipo.
        state = Path(os.environ.get("XDG_STATE_HOME", Path.home()/".local/state"))/"rcs"/"recovery"
        state.mkdir(mode=0o700, parents=True, exist_ok=True)
        target = state/(token+".json")
        with target.open("x") as f:
            json.dump({"state":"INTERRUPTED_UNCONFIRMED",
                       "time":datetime.now(timezone.utc).isoformat(),
                       "request":request,"status":status,"evidence":evidence}, f)
            f.flush()
            os.fsync(f.fileno())
        print(json.dumps({"state":"RECOVERY_ARCHIVED","path":str(target),
                          "next":"REBOOT_REQUIRED"}), flush=True)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", required=True, type=Path)
    p.add_argument("--archive", action="store_true")
    a = p.parse_args()
    try:
        recover(a.root, a.archive)
        return 0
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.SubprocessError) as e:
        print(json.dumps({"state":"RECOVERY_BLOCKED","detail":str(e)}))
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
