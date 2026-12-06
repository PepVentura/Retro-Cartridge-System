"""Expulsión experimental explícita de un USB dedicado con topología USB comprobada."""
import argparse
import json
import os
import subprocess
import time
from pathlib import Path
from safe_eject import locked, pending, inventory, select_disk, check_device, run
from steam_launcher import RUNTIME
from rcs_v03 import snapshot
from rcs_v031 import eligible, load

MESSAGES = {
    "EJECT_REQUESTED": ("Expulsión", "Comprobando..."),
    "CLOSING": ("Comprobar juego", "Espere..."),
    "SYNCING": ("Guardando datos", "Espere..."),
    "UNMOUNTING": ("Desmontando", "Espere..."),
    "POWERING_OFF": ("Desconectando", "Espere..."),
    "VERIFYING": ("Verificando", "Espere..."),
    "SAFE_TO_REMOVE": ("Retirada segura", "Retire cartucho"),
    "EJECT_BLOCKED": ("No retirar", "Expulsión fallida"),
    "EJECT_CHECKED": ("Cartucho listo", "Prueba sin cambios"),
}

def emit(state, **fields):
    print(json.dumps({"state":state,"display":MESSAGES[state],**fields},
                     ensure_ascii=False), flush=True)

def usb_identity(disk):
    # Identidad del dispositivo físico y generación de disco Linux.
    base = Path("/sys/class/block") / disk["name"]
    device = (base / "device").resolve(strict=True)
    usb = next((p for p in (device, *device.parents)
                if (p/"idVendor").is_file() and (p/"idProduct").is_file()), None)
    if usb is None:
        raise ValueError("Identidad USB no disponible")
    validate_leaf(usb)
    seq = (base/"diskseq").read_text().strip()
    if not seq.isdigit():
        raise ValueError("Generación de disco desconocida")
    return usb, seq, usb_record(usb)

def usb_record(path):
    return tuple((path/k).read_text().strip() for k in
                 ("idVendor","idProduct","busnum","devnum","bDeviceClass"))

def validate_leaf(usb):
    # Solo almacenamiento USB con interfaces exclusivamente de clase 08.
    if (usb/"bDeviceClass").read_text().strip() not in ("00","08"):
        raise ValueError("Dispositivo USB compuesto o no dedicado")
    interfaces = list(usb.glob(usb.name+":*"))
    if not interfaces or any((p/"bInterfaceClass").read_text().strip()!="08" for p in interfaces):
        raise ValueError("Interfaces USB no dedicadas a almacenamiento")
    if any((p/"idVendor").is_file() for p in usb.iterdir() if p.is_dir()):
        raise ValueError("Dispositivo USB con dependientes")

def usb_peers(target, root=Path("/sys/bus/usb/devices")):
    peers = {}
    for entry in root.iterdir():
        path = entry.resolve(strict=True)
        if path != target and (path/"idVendor").is_file():
            peers[str(path)] = usb_record(path)
    if not peers:
        raise ValueError("Inventario USB no disponible")
    return peers

def verify_peers(target, expected):
    if usb_peers(target) != expected:
        raise ValueError("Otros dispositivos USB han cambiado")

def unmounted_disk(nodes, disk, part):
    matches = [d for d in nodes if d.get("name") == disk["name"]]
    if len(matches) != 1:
        raise ValueError("Disco cambiado")
    current = matches[0]
    children = current.get("children") or []
    expected = [] if disk["name"] == part["name"] else [part]
    if len(children) != len(expected):
        raise ValueError("Particiones cambiadas")
    for now, old in zip([current]+children, [disk]+expected):
        if any(now.get(k) != old.get(k) for k in ("name","path","type","tran","uuid","maj:min")):
            raise ValueError("Identidad cambiada")
        if any(now.get("mountpoints") or []):
            raise ValueError("Volumen aún montado")
    if any(c.get("children") for c in children):
        raise ValueError("Dispositivo dependiente")
    return current

def absent(nodes, disk, part):
    def walk(items):
        for n in items:
            yield n
            yield from walk(n.get("children") or [])
    return not any(n.get("name") in {disk["name"],part["name"]} or
                   n.get("maj:min") in {disk["maj:min"],part["maj:min"]}
                   for n in walk(nodes))

def eject(root, execute=False):
    emit("EJECT_REQUESTED")
    runtime = Path(os.environ["XDG_RUNTIME_DIR"])
    RUNTIME.mkdir(mode=0o700, exist_ok=True)
    with locked(runtime/"rcs-monitor.lock"), locked(RUNTIME/"runner.lock"):
        emit("CLOSING")
        # No cerrar procesos ni resolver solicitudes pendientes en esta versión.
        if (RUNTIME/"request.json").exists():
            raise ValueError("Solicitud Steam pendiente; revisar antes de expulsar")
        matches = [(k,v) for k,v in snapshot().items() if v.resolve()==root.resolve()]
        if len(matches)!=1:
            raise ValueError("Cartucho no identificado")
        key, mounted = matches[0]
        if not eligible(key,mounted,load()):
            raise ValueError("Cartucho no autorizado")
        nodes = inventory()
        disk, part = select_disk(nodes,key)
        check_device(disk)
        check_device(part)
        # Rechazar cualquier otro disco USB: power-off puede afectar unidades hermanas.
        if sum(d.get("type")=="disk" and d.get("tran")=="usb" for d in nodes)!=1:
            raise ValueError("Hay otros discos USB conectados")
        physical = usb_identity(disk)
        peers = usb_peers(physical[0])
        emit("EJECT_CHECKED", device=part["path"], usb_path=physical[0].name,
             usb_peers=len(peers))
        if not execute:
            return
        emit("SYNCING")
        run("sync","-f",str(mounted))
        if select_disk(inventory(),key)!=(disk,part) or usb_identity(disk)!=physical:
            raise ValueError("Dispositivo cambiado")
        check_device(part)
        emit("UNMOUNTING")
        run("udisksctl","unmount","-b",part["path"],"--no-user-interaction")
        nodes = inventory()
        current = unmounted_disk(nodes,disk,part)
        if sum(d.get("type")=="disk" and d.get("tran")=="usb" for d in nodes)!=1:
            raise ValueError("Hay otros discos USB conectados")
        check_device(current)
        if usb_identity(current)!=physical:
            raise ValueError("Dispositivo cambiado")
        verify_peers(physical[0], peers)
        emit("POWERING_OFF")
        run("udisksctl","power-off","-b",disk["path"],"--no-user-interaction")
        emit("VERIFYING")
        for _ in range(10):
            if absent(inventory(),disk,part) and not Path(disk["path"]).exists() and not Path(part["path"]).exists():
                time.sleep(1)
                if absent(inventory(),disk,part) and not Path(disk["path"]).exists() and not Path(part["path"]).exists():
                    if physical[0].exists():
                        raise ValueError("Dispositivo USB físico aún presente")
                    verify_peers(physical[0], peers)
                    emit("SAFE_TO_REMOVE")
                    return
            time.sleep(0.5)
        raise ValueError("Desconexión no confirmada")

def main():
    p=argparse.ArgumentParser(description="Expulsión experimental de cartucho")
    p.add_argument("--root",required=True,type=Path)
    p.add_argument("--execute",action="store_true")
    p.add_argument("--game-closed",action="store_true",help="Confirmar cierre del juego y ausencia de otros usos")
    a=p.parse_args()
    try:
        if a.execute and not a.game_closed:
            raise ValueError("Confirme el cierre del juego antes de ejecutar")
        eject(a.root,a.execute)
        return 0
    except (OSError,ValueError,KeyError,TypeError,RuntimeError,subprocess.SubprocessError) as e:
        emit("EJECT_BLOCKED",detail=str(e))
        return 1

if __name__=="__main__":
    raise SystemExit(main())
