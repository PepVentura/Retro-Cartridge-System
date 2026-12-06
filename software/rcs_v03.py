"""Monitor experimental de cartuchos USB montados; sin ejecución automática."""
import json
import subprocess
import time
import argparse
import queue
import threading
import fcntl
import os
from pathlib import Path
from rcs_v02 import inspect

def discover(data):
    found = {}
    def walk(nodes, usb=False):
        for n in nodes:
            u = usb or n.get("tran") == "usb"
            if u:
                for m in n.get("mountpoints") or []:
                    if m and Path(m, "cartridge.json").is_file():
                        found[(n.get("name"), n.get("uuid"), m)] = Path(m)
            walk(n.get("children") or [], u)
    walk(data["blockdevices"])
    return found

def snapshot():
    return discover(json.loads(subprocess.check_output(
        ["lsblk", "-J", "-o", "NAME,TRAN,MOUNTPOINTS,UUID"],
        text=True, timeout=5)))

def validate(root):
    try:
        p, exe, missing = inspect(root)
        return ("READY" if p["launch_enabled"] and not missing else "PENDING",
                p["title"], exe, missing)
    except (OSError, ValueError, TypeError) as e:
        return ("ERROR", "", None, [str(e)])

def changes(old, new):
    return sorted(new.keys()-old.keys(), key=str), sorted(old.keys()-new.keys(), key=str)

def emit(state, **fields):
    print(json.dumps(dict(state=state, **fields), ensure_ascii=False), flush=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--interval", type=float, default=1)
    parser.add_argument("--observe", action="store_true", help="Solo detectar; no aceptar comandos")
    args = parser.parse_args()
    if not 0.25 <= args.interval <= 10:
        parser.error("intervalo entre 0.25 y 10 segundos")
    runtime = Path(os.environ["XDG_RUNTIME_DIR"])
    with (runtime/"rcs-monitor.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("Ya existe un monitor RCS", flush=True)
            return 1
        return monitor(args)

def monitor(args):
    commands = queue.Queue()
    def reader():
        for line in __import__("sys").stdin:
            commands.put(line.strip())
    if not args.observe:
        threading.Thread(target=reader, daemon=True).start()
    old, slots = {}, {}
    next_id = 1
    child, active = None, None
    emit("MONITORING")
    print("Comandos: launch NUMERO (solo binarios de confianza), quit", flush=True)
    try:
        while True:
            if child is not None and child.poll() is not None:
                emit("RETURNED", code=child.returncode)
                child, active = None, None
            try:
                new = snapshot()
            except (OSError, ValueError, subprocess.SubprocessError) as e:
                emit("SCAN_ERROR", detail=str(e))
                time.sleep(args.interval)
                continue
            added, removed = changes(old, new)
            for k in removed:
                emit("REMOVED", slot=slots.pop(k), mount=k[2])
                if k == active:
                    emit("ERROR", detail="Cartucho retirado durante ejecución; riesgo de pérdida de datos")
            for k in added:
                slots[k] = next_id
                next_id += 1
                emit("DETECTED", slot=slots[k], mount=k[2])
                emit("VALIDATING", slot=slots[k])
                state, title, _, missing = validate(new[k])
                emit(state, slot=slots[k], title=title, missing=missing)
            old = new
            while not commands.empty():
                cmd = commands.get_nowait().split()
                if cmd == ["quit"]:
                    if child is not None:
                        emit("ERROR", detail="Cierra el juego antes de salir")
                    else:
                        return 0
                elif len(cmd)==2 and cmd[0]=="launch":
                    k = next((k for k,v in slots.items() if str(v)==cmd[1]), None)
                    if child is not None or k is None:
                        emit("ERROR", detail="Juego activo o cartucho desconocido")
                        continue
                    try:
                        current = snapshot()
                        if k not in current:
                            raise ValueError("Cartucho ya no montado")
                        state, title, exe, missing = validate(current[k])
                        if state != "READY":
                            raise ValueError("Cartucho no preparado")
                        child = subprocess.Popen([str(exe)], cwd=exe.parent, stdin=subprocess.DEVNULL)
                        active = k
                        emit("RUNNING", slot=slots[k], title=title)
                    except (OSError, ValueError, subprocess.SubprocessError) as e:
                        emit("ERROR", detail=str(e))
            time.sleep(args.interval)
    except KeyboardInterrupt:
        if child is not None:
            print("Monitor detenido; comprueba el cierre del juego antes de desmontar", flush=True)
        return 0

if __name__ == "__main__":
    raise SystemExit(main())
