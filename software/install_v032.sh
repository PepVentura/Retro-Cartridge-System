#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
dir="$PWD"
mode="${1:-auto}"
case "$mode" in auto|steam|desktop) ;; *) echo "Modo inválido"; exit 2;; esac
# Ruta normal del repositorio; evitar caracteres ambiguos en unidades systemd.
if [[ ! "$dir" =~ ^/[a-zA-Z0-9_./-]+$ ]]; then echo "Ruta no admitida"; exit 2; fi
# Ejecutar únicamente con juegos cerrados.
if [[ -e "${XDG_RUNTIME_DIR:?}/rcs-steam/request.json" ]]; then
    echo "Solicitud Steam pendiente; cancelar instalación"; exit 1
fi
load_state=$(systemctl --user show -p LoadState --value rcs-monitor.service)
if [[ "$load_state" != "not-found" && -n "$load_state" ]]; then
    systemctl --user stop rcs-monitor.service
fi
mkdir -p ~/.config/systemd/user
unit=~/.config/systemd/user/rcs-monitor.service
if [[ -e "$unit" ]]; then cp -n "$unit" "$unit.pre-v032"; fi
if [[ -e ~/.config/autostart/rcs-monitor.desktop ]]; then
    mv -n ~/.config/autostart/rcs-monitor.desktop ~/.config/autostart/rcs-monitor.desktop.pre-v032
fi
systemctl --user stop 'app-rcs\x2dmonitor@autostart.service' 2>/dev/null || true
cat > "$unit" <<EOF
[Unit]
Description=Retro Cartridge System Monitor v0.3.2.1
After=graphical-session.target
PartOf=graphical-session.target
[Service]
Type=simple
WorkingDirectory=$dir
ExecStart=/usr/bin/python3 "$dir/rcs_v032.py" monitor --auto --background --launch-mode $mode
Restart=on-failure
RestartSec=3
[Install]
WantedBy=graphical-session.target
EOF
systemd-analyze --user verify "$unit"
systemctl --user daemon-reload
systemctl --user enable --now rcs-monitor.service
