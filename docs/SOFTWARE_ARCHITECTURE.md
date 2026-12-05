# Arquitectura de software

## 1. Plataforma objetivo

RCS está pensado para ejecutarse en Bazzite/Linux, integrado con la Virtual Steam Machine. No se plantea Windows como plataforma objetivo.

## 2. Componentes lógicos

### Cartridge Detector
Responsable de observar eventos de dispositivos de almacenamiento, identificar el volumen recién conectado y localizar el manifiesto. Debe usar identificadores estables del dispositivo cuando sea posible y no depender de nombres de dispositivo volátiles como `/dev/sdb`.

### Manifest Validator
Comprueba el JSON, la versión del formato, los campos obligatorios y las rutas. No ejecuta contenido del cartucho durante la validación.

### Cartridge Manager
Mantiene el estado del cartucho: ausente, detectado, validado, listo, en ejecución, pendiente de expulsión o error.

### Game Launcher
Resuelve el perfil de ejecución validado y lanza el juego mediante una integración controlada con Bazzite/Steam/Proton cuando corresponda.

### Eject Manager
Coordina el cierre del juego, la comprobación de procesos, la sincronización, el desmontaje y la liberación mecánica.

### UI Integration
Presenta el cartucho detectado y los estados de operación dentro de la experiencia de Virtual Steam Machine. La interfaz final se definirá en una fase posterior.

## 3. Flujo de estados

```text
ABSENT
  -> DETECTED
  -> VALIDATING
  -> READY
  -> RUNNING
  -> RETURNING
  -> READY
  -> EJECTING
  -> ABSENT

Cualquier fase puede pasar a ERROR cuando falle una operación.
```

El estado `READY` indica que el manifiesto y los requisitos básicos se han validado; no garantiza que el juego vaya a funcionar correctamente.

## 4. Principios de implementación

- Separar detección, validación, lanzamiento y expulsión.
- Mantener la lógica independiente de la interfaz gráfica.
- No ejecutar comandos construidos mediante concatenación insegura de cadenas.
- Registrar eventos y errores con suficiente contexto para depuración.
- Gestionar desconexiones inesperadas sin asumir que el volumen sigue disponible.
- Hacer que la expulsión sea una operación explícita y coordinada.
- Versionar el esquema del manifiesto.

## 5. Integración con Steam y Proton

El mecanismo concreto de lanzamiento está pendiente de pruebas en la instalación Bazzite de destino. Se evaluará la forma más fiable de registrar o invocar cada juego sin depender de rutas de montaje que cambien entre conexiones.

Cada perfil podrá definir, mediante campos permitidos y validados, el tipo de ejecución y sus opciones. No se permitirá que un manifiesto proporcione comandos shell arbitrarios.

## 6. Estado de implementación

En v0.1 estos componentes son módulos arquitectónicos propuestos. No se incluye aún un detector USB ni un lanzador funcional. La implementación empezará por el validador del manifiesto y una prueba de detección no destructiva.

## 7. Control de la base (revisión documental 0.3)

Arquitectura aprobada: Bazzite conserva la autoridad sobre almacenamiento, lanzamiento y desmontaje. Un servicio Python enviará estados y título validado del manifiesto al ESP32-C3 por USB serie; el firmware controlará OLED y LED y notificará pulsaciones EJECT. El SSD tendrá conexión USB independiente al anfitrión (hub opcional por evaluar).

Propuesta de protocolo versionado: mensajes JSON delimitados por salto de línea, estados ABSENT, DETECTED, VALIDATING, READY, LOADING, RUNNING, EJECTING, SAFE_TO_REMOVE y ERROR; evento EJECT_REQUEST desde la base. SAFE_TO_REMOVE solo tras confirmación del anfitrión de cierre de procesos, sincronización y desmontaje correcto. Ante fallo o pérdida de comunicación, no autorizar extracción ni liberar un eventual bloqueo. No confundir petición EJECT con permiso de retirada. Mecanismo físico, permisos Linux, identificación estable del puerto serie, reconexión, temporización y protocolo final pendientes de pruebas. No se ha implementado firmware ni servicio.

## 8. Pantalla seleccionada

D12: SSD1305 128 × 32 por SPI de fábrica. U8g2 propuesta; verificar variante del controlador y orientación. Ajustar o desplazar títulos largos según ancho real de fuente. Firmware y pruebas pendientes.

## Software v0.1 — entrega experimental

Prototipo Python de validación de manifiestos, enumeración de volúmenes montados y simulación de estados; firmware ESP32-C3 preliminar. Sin lanzamiento ni desmontaje real, sin autorización de extracción, sin validación física. Hub Elebase 60 cm y ESP32-C3 con expansión candidatos para pruebas. Véase [guía](../software/README.md). Pendiente de revisión y pruebas.

## Fuente técnica de los ejecutables

El repositorio [Retro-Cartridge-Guides](https://github.com/PepVentura/Retro-Cartridge-Guides) documenta la preparación de ports nativos/recompilados para Bazzite. El lanzador RCS no debe inferir el runtime de la consola original: toma el tipo de ejecutable, sus archivos de datos y el directorio de trabajo de cada guía y los verifica sobre el cartucho real. Para Aladdin y Kirby64: ejecutables Linux nativos con `cart.dat` y `NK4E.z64` respectivamente. Para Inhale: AppImage y datos que pueden prepararse en una ruta del usuario, aún por estudiar su portabilidad. No añadir emuladores a estas rutas. El prototipo `software/rcs.py` todavía no ejecuta juegos.

## Software v0.2 experimental

Ocho IDs sincronizados con las fichas de Guides. Nuevo esquema 2, perfiles locales y comprobación estructural; lanzamiento manual explícito de cuatro ports nativos. Los otros cuatro permanecen bloqueados por requisitos pendientes. Las partidas se documentan sin migración ni redirección. No se modifica CAD ni firmware. Véase [guía v0.2](../software/V02.md). Pruebas reales pendientes.
