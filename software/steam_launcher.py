"""Puente Steam experimental: un acceso directo local para todos los cartuchos."""
import json
import os
import re
import subprocess
import time
import uuid
from pathlib import Path
from rcs_v031 import CONFIG, eligible, load
from rcs_v03 import snapshot, validate
from session_identity import identity

RUNTIME = Path(os.environ.get("XDG_RUNTIME_DIR", "/nonexistent")) / "rcs-steam"

def gaming_mode(mode="auto"):
    if mode in ("steam", "desktop"):
        return mode == "steam"
    if mode != "auto":
        raise ValueError("Modo de lanzamiento inválido")
    service = subprocess.run(
        ["systemctl", "--user", "is-active", "gamescope-session-plus@ogui-steam.service"],
        capture_output=True, text=True, timeout=5)
    env = subprocess.run(["systemctl", "--user", "show-environment"],
                         capture_output=True, text=True, timeout=5, check=True)
    values = dict(line.split("=", 1) for line in env.stdout.splitlines() if "=" in line)
    desktop = values.get("XDG_CURRENT_DESKTOP", "").lower()
    session = values.get("DESKTOP_SESSION", "")
    state = service.stdout.strip()
    if state == "active" and desktop == "gamescope" and session == "gamescope-session-ogui-steam":
        return True
    if state in ("inactive", "unknown") and desktop == "kde" and session == "plasma":
        return False
    raise ValueError("Sesión desconocida o en transición; lanzamiento bloqueado")

def steam_url(game_id):
    if not isinstance(game_id, str) or not re.fullmatch(r"[0-9]{1,20}", game_id) or not 0 < int(game_id) < 2**64:
        raise ValueError("GameID Steam inválido")
    return "steam://rungameid/" + game_id

def write(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data))
    tmp.replace(path)

class SteamJob:
    def __init__(self, key):
        game_id = (CONFIG / "steam_gameid").read_text().strip()
        url = steam_url(game_id)
        RUNTIME.mkdir(mode=0o700, exist_ok=True)
        self.token = uuid.uuid4().hex
        self.returncode = None
        self.started = time.monotonic()
        self.confirmed = False
        # No sobrescribir una solicitud anterior sin resolución.
        request = RUNTIME / "request.json"
        if request.exists():
            raise ValueError("Solicitud Steam anterior pendiente; revisar antes de continuar")
        write(request, {"token": self.token, "key": list(key)})
        subprocess.Popen(["steam", url], stdin=subprocess.DEVNULL)
    def poll(self):
        status = RUNTIME / (self.token + ".json")
        if status.exists():
            data = json.loads(status.read_text())
            if data["state"] == "RUNNING":
                self.confirmed = True
            elif data["state"] == "RETURNED":
                self.returncode = int(data["code"])
                (RUNTIME / "request.json").unlink(missing_ok=True)
                status.unlink(missing_ok=True)
                return self.returncode
        if not self.confirmed and time.monotonic() - self.started > 60:
            # Fallo cerrado: conservar solicitud, no declarar extracción segura.
            self.returncode = 124
            return self.returncode
        return None

def run_request():
    import fcntl
    RUNTIME.mkdir(mode=0o700, exist_ok=True)
    with (RUNTIME / "runner.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        request = json.loads((RUNTIME / "request.json").read_text())
        token = request["token"]
        if not re.fullmatch(r"[0-9a-f]{32}", token):
            raise ValueError("Token inválido")
        status = RUNTIME / (token + ".json")
        if status.exists():
            raise ValueError("Solicitud ya procesada")
        code = 1
        child = None
        try:
            key = tuple(request["key"])
            root = snapshot()[key]
            state, title, exe, missing = validate(root)
            if state != "READY" or not eligible(key, root, load()):
                raise ValueError("Cartucho no autorizado o no preparado")
            child = subprocess.Popen([str(exe)], cwd=exe.parent, stdin=subprocess.DEVNULL)
            write(status, {"state": "RUNNING", "runner": identity(os.getpid()),
                           "child": identity(child.pid)})
            code = child.wait()
        finally:
            # Una interrupción del wrapper no demuestra que el hijo terminó.
            if child is None or child.poll() is not None:
                write(status, {"state": "RETURNED", "code": child.returncode if child is not None else code})
        return code

if __name__ == "__main__":
    raise SystemExit(run_request())
