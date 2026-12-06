"""RCS v0.3.2: integración experimental con Steam."""
import argparse
import hashlib
import json
import os
import fcntl
import subprocess
import time
import sys
import queue
import threading
from pathlib import Path
from datetime import datetime, timezone
from rcs_v03 import snapshot, changes, validate
from rcs_v02 import inspect
from steam_launcher import gaming_mode, SteamJob, RUNTIME
from safe_eject import pending, locked

CONFIG = Path(os.environ.get("XDG_CONFIG_HOME", Path.home()/".config"))/"rcs"
STATE = Path(os.environ.get("XDG_STATE_HOME", Path.home()/".local/state"))/"rcs"

def identity(k, root):
    if not k[1]:
        raise ValueError("UUID obligatorio")
    p, exe, missing = inspect(root)
    if not p["launch_enabled"] or missing:
        raise ValueError("Cartucho no preparado")
    h = hashlib.sha256()
    with exe.open("rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return [k[1], p["title"], h.hexdigest()]

def load():
    try:
        return json.loads((CONFIG/"trusted.json").read_text())
    except FileNotFoundError:
        return []

def save(items):
    CONFIG.mkdir(mode=0o700, parents=True, exist_ok=True)
    tmp = CONFIG/"trusted.tmp"
    tmp.write_text(json.dumps(items, indent=2))
    tmp.chmod(0o600)
    tmp.replace(CONFIG/"trusted.json")

def emit(state, **fields):
    line = json.dumps(dict(time=datetime.now(timezone.utc).isoformat(), state=state, **fields), ensure_ascii=False)
    print(line, flush=True)
    STATE.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (STATE/"events.jsonl").open("a") as f:
        f.write(line+"\n")

def eligible(k, root, trusted):
    return identity(k, root) in trusted

def main():
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=["monitor","authorize","revoke","list"])
    p.add_argument("--root", type=Path)
    p.add_argument("--uuid")
    p.add_argument("--trust-cartridge", action="store_true")
    p.add_argument("--auto", action="store_true")
    p.add_argument("--background", action="store_true")
    p.add_argument("--launch-mode", choices=["auto","steam","desktop"], default="auto")
    a = p.parse_args()
    if a.action == "list":
        print(json.dumps(load(), indent=2))
        return 0
    if a.action == "revoke":
        if not a.uuid:
            p.error("--uuid obligatorio")
        save([x for x in load() if x[0]!=a.uuid])
        return 0
    if a.action == "authorize":
        if not a.root or not a.trust_cartridge:
            p.error("--root y --trust-cartridge obligatorios")
        matches = [(k,v) for k,v in snapshot().items() if v.resolve()==a.root.resolve()]
        if len(matches)!=1:
            raise ValueError("Volumen USB no identificado")
        item = identity(*matches[0])
        save([x for x in load() if x[0]!=item[0]]+[item])
        emit("AUTHORIZED", uuid=item[0], title=item[1])
        return 0
    with (Path(os.environ["XDG_RUNTIME_DIR"])/"rcs-monitor.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX|fcntl.LOCK_NB)
        return monitor(a)

def monitor(a):
    old, slots = {}, {}
    serial = 0
    child = None
    active = None
    commands = queue.Queue()
    def reader():
        for line in sys.stdin:
            commands.put(line.strip())
    if not a.background:
        threading.Thread(target=reader, daemon=True).start()
    emit("MONITORING", auto=a.auto, launch_mode=a.launch_mode)
    RUNTIME.mkdir(mode=0o700, exist_ok=True)
    if (RUNTIME / "request.json").exists():
        try:
            with locked(RUNTIME / "runner.lock"):
                recovered = pending()
                if recovered:
                    emit("RECOVERED_RETURNED", code=recovered[2])
                    recovered[0].unlink()
                    recovered[1].unlink()
        except (OSError, ValueError, KeyError, TypeError) as e:
            emit("RECOVERY_BLOCKED", detail=str(e))
    def launch(k, automatic):
        nonlocal child, active
        try:
            if child is not None:
                raise ValueError("Juego activo")
            current = snapshot()
            if k not in current:
                raise ValueError("Cartucho no disponible")
            state, title, exe, missing = validate(current[k])
            if state != "READY":
                raise ValueError("Cartucho no preparado")
            if automatic and not eligible(k,current[k],load()):
                emit("UNAUTHORIZED", slot=slots[k], title=title)
                return
            if (RUNTIME / "request.json").exists():
                raise ValueError("Solicitud Steam pendiente; no iniciar otro juego")
            use_steam = gaming_mode(a.launch_mode)
            emit("BACKEND_SELECTED", backend="steam" if use_steam else "desktop", mode=a.launch_mode)
            if use_steam:
                if not eligible(k,current[k],load()):
                    raise ValueError("Steam requiere autorización local")
                child = SteamJob(k)
                emit("STEAM_REQUESTED",slot=slots[k],title=title)
            else:
                child = subprocess.Popen([str(exe)],cwd=exe.parent,stdin=subprocess.DEVNULL)
                emit("RUNNING",slot=slots[k],title=title,automatic=automatic,backend="desktop")
            active = k
        except (OSError,ValueError,TypeError,subprocess.SubprocessError) as e:
            emit("ERROR",detail=str(e))
    first = True
    while True:
        if child is not None:
            was_confirmed = getattr(child, "confirmed", False)
            code = child.poll()
            if isinstance(child, SteamJob) and child.confirmed and not was_confirmed:
                emit("RUNNING", backend="steam")
            if code is not None:
                if isinstance(child, SteamJob) and (RUNTIME / "request.json").exists():
                    emit("STEAM_UNCONFIRMED", code=code)
                else:
                    emit("RETURNED",code=code)
                child = None
                active = None
        try:
            new = snapshot()
        except (OSError,ValueError,subprocess.SubprocessError) as e:
            emit("SCAN_ERROR",detail=str(e))
            time.sleep(1)
            continue
        added, removed = changes(old,new)
        for k in removed:
            emit("REMOVED",slot=slots.pop(k),mount=k[2])
            if k == active:
                emit("ERROR",detail="Cartucho desaparecido durante ejecución; riesgo de pérdida de datos")
        for k in added:
            serial += 1
            slots[k] = serial
            emit("DETECTED",slot=serial,mount=k[2])
            state,title,_,missing = validate(new[k])
            emit(state,slot=serial,title=title,missing=missing)
            if a.auto and not first and state=="READY" and child is None:
                launch(k,True)
        first = False
        old = new
        while not commands.empty():
            cmd = commands.get_nowait().split()
            if cmd == ["quit"]:
                if child is None:
                    return 0
                emit("ERROR",detail="Cierra el juego primero")
            elif cmd and cmd[0]=="launch" and len(cmd)<=2:
                keys = [k for k in slots if (len(cmd)==2 and str(slots[k])==cmd[1]) or (len(cmd)==1 and validate(new[k])[0]=="READY")]
                if len(keys)==1:
                    launch(keys[0],False)
                else:
                    emit("ERROR",detail="Selecciona un slot disponible")
        time.sleep(1)

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError,ValueError,TypeError) as e:
        print("ERROR:",e,file=sys.stderr)
        raise SystemExit(1)
