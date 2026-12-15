# Game Modules — Especificación de diseño

**Revisión documental:** 0.4 · 2026-12-11. No es plano de fabricación.

## Referencia estética prioritaria
El primer diseño conceptual aprobado es la referencia maestra. No simplificar el exterior ni cambiar su tamaño sin consultar al usuario. Imagen: [rcs-concept-v0.1.jpg](../assets/concept/rcs-concept-v0.1.jpg). El usuario confirma la incorporación de la imagen y del SCAD a las fuentes del proyecto; queda pendiente el cotejo visual detallado.

Rasgos recuperados de las conversaciones: laterales inclinados, gris metalizado, frontal escalonado, logotipo circular Steam (derechos comerciales pendientes), iluminación azul perimetral inferior, pantalla frontal integrada y pulsador rectangular EJECT. No se han recuperado ángulos, radios ni códigos de color definitivos.

## Dimensiones (mm)
| Elemento | Propuesta inicial | SCAD v0.1 | Definitivo |
|---|---|---|---|
| Base ancho × fondo × alto | 180 × 126 × 56 | 160 × 110 × 55 | 180 × 126 × 76 (aprobado) |
| Cartucho | 84 × 58 × 16 | No modelado completo | 104 × 85 × 16 (aprobado) |
| Ranura | No recuperada | cart_w=104, cart_d=18 | Pendiente |
| Pared | No recuperada | 2,4 | Pendiente |
| Holgura | No recuperada | 0,6 por lado | Pendiente |
| Desplazamiento ranura | No recuperado | slot_y=12 | Pendiente |

W/D/H no garantizan la envolvente total por elementos salientes. La ranura no equivale al cartucho completo. No se ha demostrado la escala exacta del JPG. No adoptar la reducción automáticamente.

## CAD
RCS_base_v01.scad: superior, inferior, frontal, difusor y bandeja; opción conjunto. Perfiles poligonales y hull(). Pantalla, pulsador y símbolo circular simulados. Colores de visualización: superior #a6a8ad, inferior #24262b, difusor #00aaff, frontal #565a60. El difusor tiene un recorte; comprobar continuidad visual. No renderizado ni validado para imprimir en esta revisión.

## Requisitos
- Formato exterior común e interior adaptable.
- Base personalizada con conexión, guiado y expulsión, sin ordenador independiente.
- OpenSCAD paramétrico y STL para Anycubic Kobra X.
- Bazzite/Linux, detección, cartridge.json, perfil y retorno al menú.
- Expulsión segura; implementación pendiente.

## Propuestas pendientes
Guías que absorban esfuerzos, bandeja intercambiable, muestras de ajuste, definición de EJECT, fijaciones, tolerancias, ventilación, cableado y orientación de impresión tras medir hardware. Comparar vistas frontal, lateral, superior e isométrica con el JPG.

## Liberación de STL (criterios propuestos)
- [ ] Comparación estética aprobada.
- [ ] Envolvente y cartucho confirmados.
- [ ] Hardware medido.
- [ ] Ensamble, inserción, extracción y acceso probados.
- [ ] Geometría cerrada, STL y laminado comprobados.
- [ ] Prueba física y Bazzite documentados.

Véanse [estado](PROJECT_STATUS.md) y [hardware](HARDWARE.md).

## Pantalla funcional (decisión aprobada D11)

Conservar la ventana panorámica negra empotrada con texto azul del concepto original. Incorporar soporte interior desmontable y cubierta ahumada propuesta, verificando legibilidad. Reservar alojamiento para OLED candidata de 2,23 pulgadas y ESP32-C3 sin fijar cotas hasta medir módulos reales. No ampliar ni simplificar el frontal sin aprobación. Mostrar identificación del juego, carga, ejecución, errores y extracción segura; títulos largos mediante ajuste o desplazamiento. No modificar la geometría CAD en esta revisión documental.

## OLED seleccionada (D12)

Plano aportado: PCB 74,10 × 30,81 mm (texto comercial redondeado 74 × 30), área activa 55,02 × 13,10 mm, separación nominal de fijaciones 69,15 × 26 mm, cuatro orificios Ø2,2 mm. Propuesta: tornillos M2, ventana 57 × 15 mm, holgura 0,5 mm. Verificar espesor, posición real del área activa, fijaciones y conectores antes de cerrar CAD. No se modifica la envolvente aprobada ni se generan STL en esta revisión.

## D13 — Idioma de pantalla (2026-12-06)
Requisito confirmado: mensajes visibles en castellano, incluidos avisos y expulsión. Identificadores internos en inglés; títulos originales de juegos conservados. Propuesta de dos líneas breves, UTF-8 y fuente con tildes y ñ; verificar ajuste real en OLED 128 × 32. No cambia la estética ni el rótulo físico EJECT.

## D14 — Coexistencia USB (2026-12-06)
Requisito confirmado: Game Modules debe coexistir con SteamMachine UM790, su ESP32, lector NFC y hub existente. La expulsión debe dirigirse exclusivamente al almacenamiento del cartucho; preservar hubs, periféricos y comunicación de ambos proyectos. No modificar steammachine.service ni su firmware. Validar continuidad funcional antes y después de expulsar, también con el futuro hub de Game Modules.

## Requisitos vigentes de mecánica v0.7
Prevalecen sobre las propuestas históricas de este documento.

- Conservar referencia visual original, laterales inclinados, frontal escalonado, iluminación inferior azul, OLED y EJECT; acabado PLA gris/negro mate y difusor ELEGOO PLA+ translúcido. No simplificar.
- Cartucho: pared nominal 2 mm, soporte integrado en carcasa trasera específica por almacenamiento, tapa frontal desmontable y carátula intercambiable. Mantener compatibilidad futura SSD si cabe.
- Guías laterales asimétricas obligatorias: actuar antes del contacto USB, impedir inserción invertida y descargar esfuerzos del conector. Geometría exacta pendiente de prueba.
- Ventilación pasiva trasera obligatoria; rendijas propuestas de 2 mm con separación 2 mm, sin interferir con soportes ni fijaciones. Eficacia térmica pendiente.
- Base dual USB-A/C, cada cartucho un conector en posición diferenciada. Separación nominal propuesta 46 mm. Soportes desmontables, centros de tornillos 29/17 mm validados; agujeros Ø2,6 mm propuestos tras fallo de ajuste M2.
- Reserva libre de 45 mm por conector en su eje (25 rígidos + 20 cable). Con altura 76, suelo nominal 3 e inserción propuesta 15 mm, quedan 13 mm teóricos; verificar geometría y radios reales.
- Pestillo mecánico que soporte extracción sin cargar servo ni USB; SG90 solo acciona fuera de juego y tras desmontaje seguro. Propuesta de sensores de asiento, cierre y apertura. No liberar ante fallo de desmontaje.
- OLED actual SSD1309 2,42 pulgadas I2C; frontal independiente, medidas finales pendientes. ESP32-S2 Mini sustituye candidato C3. Mensajes en castellano y coexistencia SteamMachine siguen vigentes.
- Base definitiva, ventilación posterior, soportes y difusor pendientes de CAD y validación física. No fabricar en serie con esta revisión.

## Interfaz Kingston v1.0 congelada — 2026-12-11
104 × 85 × 16 mm, guías asimétricas, ventilación, soporte Kingston y collar USB integrados, chaflán nominal 0,5 mm, ajuste axial RC2 de 0,8 mm. Encaje con posicionador y USB-A confirmado; RC2 probado satisfactoriamente por usuario. No cambiar geometría sin aprobación. Eliminar retenedor independiente. USB-C pendiente de dispositivo real; bloqueo automático no validado.

## D15 — RCS Control: recuperación del enclavamiento desde Bazzite (2026-12-11)
Requisito aprobado por el usuario: pequeña aplicación gráfica de mantenimiento para abrir desde el PC un pestillo que haya quedado cerrado. El desbloqueo debe usar las mismas comprobaciones que EJECT: juego detenido, almacenamiento identificado y desmontado de forma segura, autorización vigente y sensores coherentes; ante fallo o incertidumbre no accionar apertura. Propuestas aprobadas para la fase posterior: diagnóstico ESP32 y tres sensores, expulsión segura, calibración del servo y control LED. Prever liberación mecánica de emergencia independiente del ESP32 y servo, con advertencia de apagar/desmontar antes de extraer. Diseño físico y protocolo pendientes; no implementar bypass de seguridad. No retrasar fabricación de la base.

## D16 — RCS Cartridge Rack modular y transportable (2026-12-11)
Requisito confirmado por el usuario: accesorio de almacenamiento de cartuchos basado en módulos ampliables (opción 2), con posibilidad de transporte. Desarrollar al final del proyecto, sin retrasar la base principal. Propuestas pendientes de validación: cinco cartuchos por módulo, unión desmontable entre módulos, tapa o sistema de retención para transporte, protección de conectores USB-A/C sin cargar sobre ellos, estética gris y negro mate coherente con RCS, OpenSCAD paramétrico e impresión Kobra X. Mantener geometría del cartucho v1.0. Capacidad, cierre, asa y dimensiones no aprobados todavía; verificar retención y resistencia antes de transportar.

## Integración mecánica v0.8.1–v0.8.3 — 2026-12-15
- Conservar geometría del soporte OLED v0.8.1 validado físicamente el 13/12: ventana desplazada según medidas de HARDWARE.md, fijaciones sin presión sobre cristal, cable flexible libre. Profundidad con cableado pendiente.
- Hub: conservar dimensiones interiores de probeta cuyo ajuste confirmó el usuario. Requisito funcional: acceso libre a puertos y salida del cable sin presión. Propuesta: cuna abierta, retención desmontable y fijaciones M3; comprobar posición respecto al chasis y carcasa antes de fabricar.
- Frontal: rebaje del emblema accesible desde exterior; conservar estética original. RC2 pendiente de validación física. No modificar soporte OLED validado.
- Mecanismo: elevación de 28 mm validada en banco, tapa abierta propuesta para evitar interferencia con tornillo de biela; integración, recorrido motorizado y retención mecánica sin corriente pendientes.
