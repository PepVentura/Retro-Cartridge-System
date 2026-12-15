# Game Modules — Estado del proyecto

**Revisión documental:** 1.0 · 2026-12-11
**Nombre histórico:** Retro Cartridge System (RCS).
**Fase:** prototipo mecánico v0.7 en desarrollo; cartucho v0.4 validado; software con validaciones independientes.

## Fuentes y alcance
- S1: conversación «Diseño De Cartuchos Retro», antecedentes del 3–4 de diciembre de 2026.
- S2: conversación «Evaluar módulo para juegos», 4 de diciembre de 2026.
- S3: README del repositorio RCS.
- S4: RCS_base_v01.scad, maqueta volumétrica.
- S5: instrucciones y fuentes del proyecto Game Modules.
- S6: conversación de coordinación del 4 de diciembre: el usuario confirma la incorporación de las fuentes y el procedimiento de revisión en GitHub.

La recuperación de conversaciones es parcial. Los precios son históricos.

## Registro de decisiones
| ID | Decisión | Estado |
|---|---|---|
| D01 | Cartuchos físicos con base personalizada | Confirmada |
| D02 | Bazzite/Linux | Validado con RCS-006 |
| D03 | SSD y coste contenido sin sacrificar fiabilidad | Confirmada |
| D04 | Kingston DataTraveler Exodia M 64 GB para juegos pequeños | Antecedente; alcance pendiente de reconciliar con D03 |
| D05 | Conservar estética y tamaño exterior del primer concepto | Confirmada |
| D06 | Interior adaptable y modular | Confirmada |
| D07 | OpenSCAD paramétrico, STL y Anycubic Kobra X | Requisito vigente |
| D08 | Fabricación y venta comercial con modificaciones hardware abiertas | Confirmada, sujeta a licencias |
| D09 | Adelantar la base antes de recibir SSD | Confirmada |
| D10 | ChatGPT prepara y sube cambios; usuario revisa y valida antes de integrar en main | Confirmada |
| D11 | OLED panorámica azul funcional, ESP32-C3, LED azul y EJECT de serie | Confirmada el 2026-12-04; referencias exactas pendientes |

Nota histórica: esta restricción fue sustituida por la decisión posterior de utilizar Kingston en el prototipo y reservar SSD para una evolución.

## Estado
- Concepto original: referencia visual incorporada a las fuentes según el usuario.
- Base: maqueta SCAD v0.1 de cinco piezas, sin validación.
- Cartucho: formato común; dimensiones pendientes.
- SSD: opción de 32,19 € seleccionada, llegada prevista 2026-12-05; modelo y capacidad pendientes.
- Electrónica: arquitectura aprobada D11; componentes exactos y pruebas pendientes.
- Software: v0.3.2.1 lanzamiento Steam validado con RCS-006; v0.4 etapa 1 experimental.
- STL: no hay finales validados.

## Discrepancias
Propuesta inicial: base 180 × 126 × 56 mm, cartucho 84 × 58 × 16 mm. No consta aprobación explícita de las cifras. SCAD v0.1: base 160 × 110 × 55 mm, ranura parametrizada para 104 × 18 mm. No adoptar la reducción automáticamente.

## Arquitectura y catálogo
Periférico USB sin ordenador independiente; el anfitrión detecta la unidad, valida cartridge.json, aplica perfil y retorna al menú de Virtual Steam Machine. Detección y lanzamiento manual demostrados; retorno a Steam pendiente.
Catálogo vigente: [GAME_CATALOG.md](GAME_CATALOG.md). RCS-006 validado; los demás pendientes.

## Próximos pasos propuestos
- [ ] Cotejar imagen original y maqueta.
- [ ] Confirmar envolvente exterior.
- [ ] Identificar, medir y probar SSD en Bazzite.
- [ ] Definir conector, guía, soporte y expulsión segura.
- [ ] Seleccionar y medir OLED y ESP32-C3; probar comunicación USB y estados en Bazzite.
- [ ] Probar ajuste y exportar STL validados.
- [ ] Validar detección, manifiesto, lanzamiento y desmontaje.

## Control documental
ChatGPT prepara cambios en ramas y solicitudes de cambios; el usuario valida antes de integrar. Registrar fecha, fuente y aprobación. No modificar decisiones aprobadas sin consulta.
Licencias declaradas: MIT software, CERN-OHL-S-2.0 hardware, CC BY 4.0 documentación, LICENSE-MEDIA.md imágenes. No conceden derechos sobre marcas ni juegos de terceros.

## Decisión D12 — 2026-12-04

Usuario aprueba OLED azul SSD1305 2,23 pulgadas 128 × 32 y uso SPI de fábrica. Selección confirmada; compra, medidas físicas y validación eléctrica pendientes. GPIO y soporte M2 provisionales. Véanse hardware y especificación.

## Software v0.1 — entrega experimental

Prototipo Python de validación de manifiestos, enumeración de volúmenes montados y simulación de estados; firmware ESP32-C3 preliminar. Sin lanzamiento ni desmontaje real, sin autorización de extracción, sin validación física. Hub Elebase 60 cm y ESP32-C3 con expansión candidatos para pruebas. Véase [guía](../software/README.md). Pendiente de revisión y pruebas.

## Nueva fuente documental: Retro-Cartridge-Guides

Enlace aportado por el usuario el 2026-12-04: https://github.com/PepVentura/Retro-Cartridge-Guides. README y tres guías revisados. Confirman la intención de ejecutar ports PC, no emuladores convencionales, para Aladdin, Kirby 64 e Inhale/Kirby Forgotten Land. Detalles por entrada en [GAME_CATALOG.md](GAME_CATALOG.md). El repositorio de guías no incluye Pokopia. RCS todavía no ha validado la ejecución de esos ports en el UM790 ni en cartuchos reales.

## Software v0.2 experimental

Ocho IDs sincronizados con las fichas de Guides. Nuevo esquema 2, perfiles locales y comprobación estructural; lanzamiento manual explícito de cuatro ports nativos. Los otros cuatro permanecen bloqueados por requisitos pendientes. Las partidas se documentan sin migración ni redirección. No se modifica CAD ni firmware. Véase [guía v0.2](../software/V02.md). Pruebas reales pendientes.

## Validación física v0.2.1 — 2026-12-06

Usuario confirma 13/13 pruebas, READY, RUNNING y RETURNED 0 con SpaghettiKart 1.0.0 y mod HD. USB provisional ext4 CART_MK64 de 7,5 GiB. Prueba de persistencia 8/8: nuevo trofeo, cambio de huella de default.sav, cierre, desmontaje, reinserción y recuperación del trofeo. No demuestra portabilidad entre equipos ni valida SSD definitivo.

## v0.3 experimental

Monitor de volúmenes USB montados, validación automática y lanzamiento explícito por slot. Pruebas pendientes. Véase [V03](../software/V03.md). Sin cambios mecánicos ni electrónicos.

## Validación funcional v0.3 — 2026-12-06

RCS-006: usuario confirma detección, retirada, reinserción con nuevo slot, rechazo del slot anterior, lanzamiento y RETURNED 0. Nueve comprobaciones funcionales satisfactorias; 16 pruebas unitarias aún sin resultado comunicado.

## v0.3.1

Usuario aprueba desarrollar lanzamiento automático autorizado. Prototipo con autorización local revocable, registro y autoinicio KDE opcional. Véase [V031](../software/V031.md). Validado en KDE: 18/18 pruebas unitarias y 11/11 comprobaciones funcionales comunicadas. Sin cambios hardware.

## v0.3.2 — Steam Integration

Servicio systemd validado en Gaming Mode: montaje, detección, autorización y audio correctos; lanzamiento directo sin imagen. Registro de SIGBUS tras desaparición del montaje. Usuario confirma ejecución visible mediante acceso directo Steam y aprueba preparar PR. Propuesta experimental: un acceso directo local reutilizable, solicitud y seguimiento del hijo, sin expulsión automática. Véase [V032](../software/V032.md). Pruebas nuevas pendientes.

### Hotfix v0.3.2.1 (propuesto)
Diagnóstico físico: target Gamescope inactivo en ambos modos; servicio Gamescope Plus activo y variables gamescope en Gaming Mode. Corrección del detector, instalador y selección explícita de backend. Integración Steam aún experimental; ver software/V032.md. No se declara validación funcional ni expulsión segura.

## Validación v0.3.2.1 y comienzo v0.4
Usuario confirma 24/24 pruebas, instalación, lanzamiento automático en Gaming Mode con imagen, audio y mandos, salida mediante menú Steam y segundo lanzamiento tras reinserción. Primera salida SIGSEGV -11; segunda sin RETURNED antes de cambio de sesión. Cierre limpio no confirmado. Usuario aprueba PR #11 para iniciar Safe Eject. Primera etapa: recuperación conservadora de resultado Steam y CLI de comprobación/desmontaje experimental, sin autorización física de retirada. Véase [V04](../software/V04.md). Sin cambios CAD, firmware o SteamMachine.

## v0.4.1 Session Recovery (experimental)
Usuario comunica 29/29 pruebas v0.4 y bloqueo correcto de desmontaje. Solicitud residual RUNNING sin PID; runner libre, pgrep sin coincidencias y fuser solo kernel mount. Usuario aprueba PR #12. Registro de identidad Linux de procesos y diagnóstico/archivo explícito de sesión interrumpida, sin borrar solicitud ni autorizar extracción. Recuperación completa y pruebas nuevas pendientes. Véase V04. Sin cambios hardware.

## Validación v0.4.1 y v0.5 propuesta
35/35 pruebas comunicadas. RCS-006: RECOVERY_REQUIRED, LEGACY_OR_INCOMPLETE, archivo INTERRUPTED_UNCONFIRMED persistente tras reinicio; EJECT_CHECKED sin código previo. CLI v0.4 sincronizó y desmontó /dev/sda1; lsblk y findmnt confirmaron ausencia de montaje. power-off manual de /dev/sda sin error; ambos nodos desaparecieron. No se ha probado SSD definitivo ni hub. Usuario aprueba PR #13 y requisito D13: pantalla en castellano. v0.5 CLI experimental integra secuencia para USB directo dedicado, monitor detenido y cierre confirmado por operador; no integra aún firmware ni cierre de juegos activos.

## v0.5.1 — Compatibilidad USB experimental
43/43 pruebas v0.5 confirmadas. Diagnóstico bloqueado por hub. RCS-006 Silicon Motion 090c:1000, ruta 1-2.1, USB 480 Mbit/s, padre VIA Labs 2109:2822; CH340 1a86:7523 en bus 005, hub Terminus 1a40:0101 con teclado y ratón en bus 007. No se confirma ubicación física de hubs ni identidad del CH340. Usuario recuerda hub para ESP y NFC y aprueba PR #14 y D14. Se permite almacenamiento dedicado tras hub, se conserva restricción de un solo disco USB y se verifica inventario de otros dispositivos antes/después. Seis pruebas nuevas pendientes. Sin cambios en SteamMachine, CAD ni firmware.

## Actualización mecánica vigente — 2026-12-11
Las decisiones siguientes prevalecen sobre las propuestas históricas anteriores. Fuente: conversación de desarrollo Game Modules y pruebas físicas comunicadas por el usuario.

- Base 180 × 126 × 76 mm aprobada; conservar estética original, gris y negro mate y difusor translúcido.
- Cartucho 104 × 85 × 16 mm: v0.4 impreso, montado y ajuste satisfactorio. Pokopia ejecutado desde Kingston 64 GB sin tirones comunicados. No equivale a validar todos los juegos ni SSD.
- v0.5: soporte integrado en carcasa específica por dispositivo, tapa común, ventilación y guías asimétricas obligatorias. Carcasa en impresión; guías y conexión conjunta pendientes.
- Soportes USB-A/C: ajuste y distancias entre tornillos confirmados; agujeros M2 originales demasiado pequeños. Corrección nominal Ø2,6 mm pendiente de prueba.
- Reserva de cable de 20 mm detrás de cada conector, además de 25 mm rígidos. Separación de centros 46 mm e inserción 15 mm son propuestas pendientes de validación.
- Electrónica actual: ESP32-S2 Mini, hub UGREEN CM195, SG90, OLED SSD1309 2,42 pulgadas I2C (recepción prevista 14/12), WS2812B y EJECT metálico. Sustituyen candidatos históricos donde corresponda.
- Pendientes: pestillo mecánico sin consumo de retención, microrruptores, presupuesto USB e inrush, integración segura con Bazzite, interferencias, frontal OLED y carcasa definitiva. Objetivo de montaje 15/12, no garantía.
- No se declara STL definitivo ni validación de la base. Numeración mecánica independiente del software.

## Cartucho v1.0 — validación física 2026-12-11
Usuario confirma encaje v0.5 con posicionador y USB-A instalado; leve rebaba en rebaje de bloqueo. RC1 integra collar USB y chaflán de 0,5 mm; juego longitudinal observado 1 mm. RC2 añade 0,8 mm al tope posterior; usuario imprime y confirma funcionamiento perfecto. Holgura objetivo 0,2 mm, no medida. Se congela geometría Kingston, sin retenedor independiente. USB-C de almacenamiento, bloqueo automático y base completa pendientes. Prototipos base v0.7.1–0.7.3 no validados físicamente.

## D15 — Aplicación de mantenimiento Bazzite
Confirmado por usuario el 11/12/2026: RCS Control permitirá solicitar desbloqueo desde PC bajo las mismas condiciones de seguridad que EJECT. Diagnóstico y calibración previstos; contemplar liberación mecánica de emergencia independiente. Implementación y pruebas pendientes, después de la fabricación de la base. Véase DESIGN_SPECIFICATION.md, D15.

## D16 — Accesorio de almacenamiento y transporte
Usuario confirma concepto modular ampliable tipo opción 2 y posibilidad de transporte. RCS Cartridge Rack queda pendiente para el final del proyecto. No se ha iniciado CAD ni fabricación; capacidad y sistema de cierre pendientes. Véase DESIGN_SPECIFICATION.md, D16.

## Validaciones mecánicas — 2026-12-15
- OLED recibido el 13/12; probeta v0.8.1 montada, usuario confirma ventana enrasada, fijaciones correctas y ausencia de presión sobre cristal. Electrónica y cableado pendientes.
- Hub UGREEN: usuario confirma ajuste perfecto en longitud y anchura de la probeta. Fotografías muestran pared terminal que obstaculiza cable y paredes laterales que dificultan acceso a puertos. Soporte definitivo abierto pendiente.
- Banco de pestillo: deslizamiento manual y encaje en probeta confirmados; biela pivota correctamente, agujero nominal 1,8 mm elegido. Elevación de 28 mm comprobada por usuario; interferencia del tornillo con tapa motivó propuesta v0.8.0 de tapa abierta. Validación motorizada y retención sin corriente pendientes.
- Frontal v0.8.2 RC1: usuario detectó rebaje de emblema en cara interior; RC2 corregido según conversación, impresión y unión pendientes de confirmación. No liberar carcasa completa hasta verificar integración.
- Pololu: retraso de ocho días comunicado el 12/12; recepción actual no confirmada. No modifica requisito de alimentación USB.
