# Game Modules Software v0.1 — prototipo

## Prueba sin hardware
Desde la raíz del repositorio:
```sh
cd software
python3 -m unittest -v
python3 rcs.py
python3 rcs.py --root ../examples
```
El simulador emite JSON por consola. No ejecuta juegos, monta, desmonta ni expulsa discos. El ejemplo histórico puede validarse como plantilla pendiente; no implica juego listo.

## Bazzite
`python3 rcs.py --scan` enumera volúmenes USB ya montados con manifiesto mediante lsblk; no monta nada ni vigila eventos continuamente. Para USB serie, instalar pyserial en un entorno virtual (no modificar el sistema base):
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 rcs.py --port /dev/ttyACM0
```
Identificar el puerto real y permisos antes de usarlo. El simulador transmite estados pero aún no recibe eventos EJECT ni envía latidos periódicos; firmware entra en error tras 15 s sin mensajes. No usar como servicio de producción.

## Firmware
Proyecto PlatformIO en firmware/rcs_base. Compilar con pio run desde esa carpeta. Perfil genérico ESP32-C3, constructor OLED y USB CDC pendientes de verificar en placa real. No conectar LED directamente al GPIO: usar etapa de potencia. Comprobar 3,3 V y pinout antes de alimentar OLED. EJECT a GND con pull-up interno. No hay actuador ni autorización real de retirada.

## Protocolo provisional
JSON UTF-8 delimitado por LF, 115200, v=1. Host: type STATE, state, title, simulation=true. Base: type EJECT_REQUEST. El firmware no concede SAFE_TO_REMOVE en esta versión. Los estados de carga y juego son simulados. Pantalla provisional ASCII truncada; desplazamiento y acentos pendientes.

## Límites
No hay lanzamiento Steam/Proton, monitor continuo, desmontaje real, retorno al menú, gestión de procesos ni bloqueo físico. Los tipos native/proton son propuestas de validación estructural, no perfiles ejecutables. No se ha compilado firmware ni probado Bazzite o hardware. No modificar CAD. Hub Elebase 60 cm y ESP32-C3 con expansión candidatos para pruebas; medidas y alimentación pendientes.
