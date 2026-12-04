"""Prototipo RCS: simulación y validación de volúmenes montados, sin ejecutar juegos."""
import argparse
import json
import re
import subprocess
from pathlib import Path

STATES = {"ABSENT","DETECTED","VALIDATING","READY","LOADING","RUNNING","EJECTING","SAFE_TO_REMOVE","ERROR"}

def validate(root):
    root = Path(root).resolve(strict=True)
    p = root / "cartridge.json"
    if p.is_symlink() or not p.is_file():
        raise ValueError("Manifiesto ausente o enlace no permitido")
    with p.open("rb") as f:
        raw = f.read(65537)
    if len(raw) > 65536:
        raise ValueError("Manifiesto demasiado grande")
    m = json.loads(raw)
    if not isinstance(m, dict) or type(m.get("schema_version")) is not int or m["schema_version"] != 1:
        raise ValueError("Esquema no admitido")
    for key in ("cartridge_id","title","platform","category","storage_class","version"):
        v = m.get(key)
        if not isinstance(v,str) or not v.strip() or len(v)>120 or any(ord(c)<32 for c in v):
            raise ValueError("Campo inválido: "+key)
    if not re.fullmatch(r"RCS-[A-Z0-9]{3,16}",m["cartridge_id"]):
        raise ValueError("Identificador inválido")
    e = m.get("execution")
    if not isinstance(e,dict) or e.get("type") not in ("pending","native","proton"):
        raise ValueError("Tipo de ejecución no admitido")
    for value in (e.get("entrypoint"),e.get("runtime"),(m.get("artwork") or {}).get("cover")):
        if value is None:
            continue
        if not isinstance(value,str) or Path(value).is_absolute() or ".." in Path(value).parts:
            raise ValueError("Ruta no permitida")
        if not (root/value).resolve().is_relative_to(root):
            raise ValueError("Ruta fuera del cartucho")
    if e["type"] != "pending" and (not e.get("entrypoint") or not (root/e["entrypoint"]).is_file()):
        raise ValueError("Falta ejecutable")
    return m

def packet(state,title="",simulation=True):
    if state not in STATES:
        raise ValueError("Estado inválido")
    return json.dumps({"v":1,"type":"STATE","state":state,"title":title,"simulation":simulation},ensure_ascii=True)+"\n"

def scan():
    data=json.loads(subprocess.check_output(["lsblk","-J","-o","NAME,TRAN,MOUNTPOINTS,UUID"],text=True))
    def walk(nodes,usb=False):
        for n in nodes:
            is_usb=usb or n.get("tran")=="usb"
            if is_usb:
                for mount in n.get("mountpoints") or []:
                    if mount and Path(mount,"cartridge.json").is_file():
                        print(json.dumps({"mount":mount,"uuid":n.get("uuid")}))
            walk(n.get("children") or [],is_usb)
    walk(data["blockdevices"])

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path)
    p.add_argument("--scan",action="store_true")
    p.add_argument("--port")
    args=p.parse_args()
    if args.scan:
        scan()
        return
    serial_port=None
    if args.port:
        import serial
        serial_port=serial.Serial(args.port,115200,timeout=0.1,write_timeout=1)
    def send(state,title=""):
        line=packet(state,title)
        print(line,end="")
        if serial_port:
            serial_port.write(line.encode("ascii"))
    try:
        title="Return to Castle Wolfenstein"
        if args.root:
            send("DETECTED")
            send("VALIDATING")
            try:
                title=validate(args.root)["title"]
            except (ValueError,OSError,TypeError,AttributeError) as exc:
                send("ERROR")
                print(exc)
                return
        send("READY",title)
        while True:
            cmd=input("Estado simulado (load/play/ready/eject/remove/error/quit): ").strip()
            if cmd=="quit": break
            state={"load":"LOADING","play":"RUNNING","ready":"READY","eject":"EJECTING","remove":"ABSENT","error":"ERROR"}.get(cmd)
            if state: send(state,title if state!="ABSENT" else "")
    finally:
        if serial_port: serial_port.close()

if __name__=="__main__":
    main()
