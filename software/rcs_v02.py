"""RCS v0.2: comprobación y lanzamiento manual explícito de ports de confianza."""
import argparse
import json
import os
import subprocess
from pathlib import Path
from rcs import scan

PROFILES = json.loads(Path(__file__).with_name("profiles_v02.json").read_text())

def inside(root, relative):
    p = Path(relative)
    if p.is_absolute() or ".." in p.parts:
        raise ValueError("Ruta no permitida")
    target = (root / p).resolve()
    if not target.is_relative_to(root):
        raise ValueError("Ruta fuera del cartucho")
    return target

def inspect(root):
    root = Path(root).resolve(strict=True)
    manifest = inside(root, "cartridge.json")
    if not manifest.is_file():
        raise ValueError("Falta cartridge.json")
    with manifest.open("rb") as f:
        raw = f.read(65537)
    if len(raw) > 65536:
        raise ValueError("Manifiesto demasiado grande")
    m = json.loads(raw)
    if not isinstance(m, dict) or type(m.get("schema_version")) is not int or m["schema_version"] != 2:
        raise ValueError("Se requiere manifiesto v2; no migrar IDs antiguos automáticamente")
    ident = m.get("cartridge_id")
    if not isinstance(ident, str) or ident not in PROFILES:
        raise ValueError("ID desconocido")
    p = PROFILES[ident]
    if any(m.get(k) != p[v] for k,v in (("title","title"),("platform","platform"),("volume_label","label"))):
        raise ValueError("Identidad no coincide con catálogo local")
    if m.get("execution") != {"type":p["type"],"entrypoint":p["entrypoint"]}:
        raise ValueError("Perfil no coincide con catálogo local")
    missing = []
    executable = None
    if p["entrypoint"]:
        executable = inside(root,p["entrypoint"])
        if not executable.is_file() or not os.access(executable,os.X_OK):
            missing.append(p["entrypoint"]+" (archivo ejecutable)")
        for name in p["required"]:
            path = inside(root,str(executable.parent.relative_to(root)/name))
            if not path.is_file():
                missing.append(name)
    return p, executable, missing

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action",choices=["scan","check","launch"])
    parser.add_argument("--root",type=Path)
    parser.add_argument("--trust-cartridge",action="store_true",help="Confirmar que conoce y confía en los binarios")
    a=parser.parse_args()
    if a.action=="scan":
        scan()
        return 0
    if not a.root:
        parser.error("--root obligatorio")
    try:
        p,exe,missing=inspect(a.root)
        ready=p["launch_enabled"] and not missing
        print(json.dumps({"title":p["title"],"state":"READY" if ready else "PENDING","missing":missing,"pending":p["pending"],"saves":p["saves"]},ensure_ascii=False),flush=True)
        if a.action=="check":
            return 0 if ready else 2
        if not ready or not a.trust_cartridge:
            raise ValueError("Lanzamiento bloqueado: requisitos pendientes o falta consentimiento explícito")
        print("RUNNING",flush=True)
        code=subprocess.run([str(exe)],cwd=exe.parent,check=False).returncode
        print("RETURNED",code,flush=True)
        return code if code>=0 else 1
    except (OSError,ValueError,TypeError) as e:
        print("ERROR:",e)
        return 1

if __name__=="__main__":
    raise SystemExit(main())
