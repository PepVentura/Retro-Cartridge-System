#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
dir="$PWD"
# Ejecutar únicamente con juegos cerrados.
if [[ -e "${XDG_RUNTIME_DIR:?}/rcs-steam/request.json" ]]; then
    echo "Solicitud Steam pendiente; cancelar instalación"; exit 1
fi
systemctl --user stop rcs-monitor.service
mkdir -p ~/.config/systemd/user
unit=~/.config/systemd/user/rcs-monitor.service
if [[ -e "$unit" ]]; then cp -n "$unit" "$unit.pre-v032"; fi
if [[ -e ~/.config/autostart/rcs-monitor.desktop ]]; then
    mv -n ~/.config/autostart/rcs-monitor.desktop ~/.config/autostart/rcs-monitor.desktop.pre-v032
fi
systemctl --user stop 'app-rcs\x2dmonitor@autostart.service' 2>/dev/null || true
cat > "$unit" <<EOF
[Unit]
Description=Retro Cartridge System Monitor v0.3.2
After=graphical-session.target
PartOf=graphical-session.target
[Service]
Type=simple
WorkingDirectory="$dir"
ExecStart=/usr/bin/python3 "$dir/rcs_v032.py" monitor --auto --background
Restart=on-failure
RestartSec=3
[Install]
WantedBy=graphical-session.target
EOF
systemctl --user daemon-reload
systemctl --user enable --now rcs-monitor.service
