"""Identidad Linux del proceso, resistente a reutilización de PID."""
from pathlib import Path

def identity(pid):
    if type(pid) is not int or pid <= 0:
        raise ValueError("PID inválido")
    try:
        raw = Path(f"/proc/{pid}/stat").read_text()
    except FileNotFoundError:
        return None
    fields = raw.rsplit(")", 1)[1].split()
    return {"pid": pid, "start_ticks": int(fields[19]),
            "boot_id": Path("/proc/sys/kernel/random/boot_id").read_text().strip()}

def active(record):
    if not isinstance(record, dict):
        raise ValueError("Identidad ausente")
    if set(record) != {"pid", "start_ticks", "boot_id"}:
        raise ValueError("Identidad incompleta")
    if type(record["start_ticks"]) is not int or not isinstance(record["boot_id"], str):
        raise ValueError("Identidad inválida")
    return identity(record["pid"]) == record
