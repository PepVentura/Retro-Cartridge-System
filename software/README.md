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


## v0.5.2 — Pokopia Integration

RCS-004: Recompia 0.16.0, ext4, CART_POKOPIA. Ejecutable nativo `PokopiaRecomp-0.16.0/pkp`, directorio de trabajo su carpeta, biblioteca obligatoria `libpkp_rt.so`. No requiere Proton para el lanzamiento directo probado. El usuario confirmó imagen, audio, mando, cierre con código 0, recuperación y persistencia tras desmontaje y reinserción; ldd sin dependencias ausentes. Detección, retirada y reinserción confirmadas con el perfil anterior PENDING. La ubicación efectiva de escritura de save/ aún requiere comprobación por hashes o fechas; portable describe la persistencia observada en el mismo equipo, no entre equipos.

Tras actualizar, detener el monitor, sustituir el manifiesto antiguo por el ejemplo RCS-004 (guardar copia fuera del cartucho), ejecutar check con rcs_v02.py y autorizar explícitamente mediante rcs_v031.py authorize --root RUTA --trust-cartridge. Probar reinserción en KDE y Gaming Mode con rcs_v032.py. READY solo valida estructura; no garantiza todos los datos del juego. No se modifica la expulsión segura ni se da por validada su coexistencia con SteamMachine. No se incluyen binarios comerciales. Las actualizaciones de versión del juego requieren revisar el perfil.

## v0.5.3 — Session Independence

El instalador `install_v032.sh` migra el servicio a `default.target`. Véase [V053.md](V053.md) para evidencia, actualización, restauración y límites. Prueba manual de continuidad y lanzamiento Steam de RCS-004 con salida 0 superada; instalador actualizado y regresiones pendientes.
