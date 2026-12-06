"""Primera etapa Safe Eject: operación explícita, sin cierre forzado."""
import argparse
import fcntl
import json
import os
import re
import stat
import subprocess
from pathlib import Path
from rcs_v03 import snapshot
from rcs_v031 import eligible, load
from steam_launcher import RUNTIME
from contextlib import contextmanager

@contextmanager
def locked(path):
    with path.open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield

def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True, timeout=30).stdout

def pending():
    request = RUNTIME / "request.json"
    if not request.exists():
        return None
    data = json.loads(request.read_text())
    token = data["token"]
    if not re.fullmatch(r"[0-9a-f]{32}", token):
        raise ValueError("Token inválido")
    status = RUNTIME / (token + ".json")
    if not status.exists():
        raise ValueError("Solicitud Steam sin confirmación; no desmontar")
    result = json.loads(status.read_text())
    if result.get("state") != "RETURNED" or type(result.get("code")) is not int:
        raise ValueError("Cierre Steam no confirmado; no desmontar")
    return request, status, result["code"]

def inventory():
    return json.loads(run("lsblk", "-J", "-o",
        "NAME,PATH,TYPE,TRAN,UUID,MAJ:MIN,MOUNTPOINTS"))["blockdevices"]

def select_disk(nodes, key):
    name, uuid, mount = key
    if not uuid or not mount:
        raise ValueError("Identidad incompleta")
    matches = []
    for disk in nodes:
        if disk.get("type") != "disk" or disk.get("tran") != "usb":
            continue
        children = disk.get("children") or []
        # Solo disco USB dedicado con una partición, o sistema de archivos directo.
        if len(children) > 1:
            continue
        part = children[0] if children else disk
        if part.get("children") or (children and part.get("type") != "part"):
            continue
        if (part.get("name"), part.get("uuid")) != (name, uuid):
            continue
        if [m for m in part.get("mountpoints") or [] if m] != [mount]:
            continue
        if children and any(disk.get("mountpoints") or []):
            continue
        matches.append((disk, part))
    if len(matches) != 1:
        raise ValueError("Se requiere un disco USB dedicado, con un único volumen montado")
    return matches[0]

def check_device(node):
    path = node["path"]
    if not re.fullmatch(r"/dev/[a-zA-Z0-9_-]+", path):
        raise ValueError("Ruta de dispositivo inesperada")
    info = os.stat(path)
    if not stat.S_ISBLK(info.st_mode):
        raise ValueError("No es dispositivo de bloques")
    if f"{os.major(info.st_rdev)}:{os.minor(info.st_rdev)}" != node["maj:min"]:
        raise ValueError("Dispositivo cambiado")

def eject(root, execute=False):
    runtime = Path(os.environ["XDG_RUNTIME_DIR"])
    RUNTIME.mkdir(mode=0o700, exist_ok=True)
    with locked(runtime / "rcs-monitor.lock"), locked(RUNTIME / "runner.lock"):
        previous = pending()
        matches = [(k,v) for k,v in snapshot().items() if v.resolve() == root.resolve()]
        if len(matches) != 1:
            raise ValueError("Cartucho montado no identificado")
        key, mounted = matches[0]
        if not eligible(key, mounted, load()):
            raise ValueError("Cartucho no autorizado")
        disk, part = select_disk(inventory(), key)
        check_device(disk)
        check_device(part)
        print(json.dumps({"state":"EJECT_CHECKED","device":part["path"],
                          "previous_code":previous[2] if previous else None}), flush=True)
        if not execute:
            return
        # No forzar ni usar desmontaje lazy. UDisks debe rechazar un volumen ocupado.
        run("sync", "-f", str(mounted))
        if select_disk(inventory(), key) != (disk, part):
            raise ValueError("Inventario cambiado")
        check_device(part)
        run("udisksctl", "unmount", "-b", part["path"], "--no-user-interaction")
        print(json.dumps({"state":"UNMOUNTED","device":part["path"]}), flush=True)
        # No declarar SAFE_TO_REMOVE: falta verificar ciclo de vida completo y
        # desconexión del disco; el usuario debe completar expulsión con el sistema.
        if previous:
            previous[0].unlink()
            previous[1].unlink()
        print(json.dumps({"state":"EJECT_REVIEW_REQUIRED"}), flush=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    try:
        eject(args.root, args.execute)
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(json.dumps({"state":"EJECT_BLOCKED","detail":str(exc)}))
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
