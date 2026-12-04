# Hardware

**Revisión documental 0.3 · 2026-12-04**

El SSD es el requisito vigente del prototipo. Las clases y referencias de pendrive descritas abajo son antecedentes, no sustituciones aprobadas.

## 1. Concepto general

El sistema se divide en dos elementos físicos:

- **Cartucho:** carcasa coleccionable que contiene una unidad de almacenamiento USB.
- **Cargador:** periférico de sobremesa que guía el cartucho, realiza la conexión y ofrece retención y expulsión.

El PC con Bazzite es quien detecta y gestiona la unidad. El cargador no necesita una Raspberry Pi ni otro ordenador dedicado.

## 2. Diseño industrial de referencia

La dirección visual aprobada es retrofuturista original, no una réplica literal de una consola histórica:

- Cargador en tonos gris y negro.
- Ranura de inserción frontal o superior.
- Iluminación LED azul de estado.
- Botón físico **EJECT**.
- Cartuchos con carátulas intercambiables, nombre, plataforma, categoría, número de colección y capacidad.

El concepto visual sirve como referencia estética; no constituye todavía un plano mecánico.

## 3. Cartucho

Requisitos preliminares:

- Mismo volumen exterior y geometría de guiado para toda la colección.
- Interior modular para alojar distintos dispositivos USB.
- Acceso al conector USB sin forzar ni cargar lateralmente el puerto.
- Retención mecánica que evite desconexiones accidentales.
- Identificación legible del cartucho.
- Posibilidad de sustituir la etiqueta o carátula.

Se contemplan soportes interiores intercambiables para memorias USB compactas y, si un juego lo justifica, unidades SSD. Las dimensiones finales se definirán midiendo el dispositivo real que se vaya a montar.

## 4. Clases de almacenamiento orientativas (históricas)

| Clase | Medio previsto | Uso |
|---|---|---|
| Classic | Pendrive económico | Juegos pequeños y ports ligeros |
| Standard | Pendrive de mayor capacidad/rendimiento | Juegos de tamaño medio |
| Premium | SSD | Juegos grandes o cargas que justifiquen el coste |

La clase no debe asignarse únicamente por prestigio: capacidad, velocidad sostenida, temperatura, fiabilidad y precio deben justificarla.

## 5. Primera unidad candidata

Se ha considerado como candidata una **Kingston DataTraveler Exodia M de 64 GB, USB 3.2 Gen 1, USB-A**. Es una referencia de compra preliminar, no una pieza adquirida ni una dimensión confirmada.

Antes de diseñar el alojamiento definitivo habrá que medir la unidad física, comprobar su orientación de conexión y validar que la carcasa permita insertarla y extraerla sin tensión.

## 6. Cargador: bloques funcionales

1. Guías de entrada.
2. Conector USB de acoplamiento.
3. Retención mecánica.
4. Mecanismo de expulsión accionado por EJECT.
5. Indicador LED de estado/actividad.
6. Carcasa y base.

La secuencia de expulsión deberá coordinarse con el software: primero solicitar desmontaje seguro, después liberar mecánicamente el cartucho. No debe expulsarse una unidad montada o en uso.

## 7. Electrónica: arquitectura aprobada

Configuración aprobada el 2026-12-04: pantalla OLED panorámica azul, ESP32-C3, iluminación azul y pulsador EJECT de serie. Candidatos: OLED 2,23 pulgadas 128 × 32 y ESP32-C3 Super Mini. Referencias comerciales, controlador de pantalla, interfaz I²C/SPI, pinout, alimentación y dimensiones reales pendientes de verificación. El SSD se conecta al anfitrión por USB, no al ESP32.

## 8. Diseño e impresión 3D

El diseño CAD se desarrollará de forma paramétrica, preferentemente en OpenSCAD, y se validará para impresión en la Anycubic Kobra X.

No se publican dimensiones ni STL definitivos en esta versión. Primero se validarán el dispositivo USB real, las tolerancias, el recorrido de inserción y la solución de expulsión.

## 9. Selección actual y precios históricos

| Componente | Precio | Estado |
|---|---:|---|
| Unidad comercializada como USB con tecnología SSD | 32,19 € | Seleccionada; recepción prevista 2026-12-05; marca, modelo, capacidad, interfaz y dimensiones pendientes |
| Kingston DataTraveler Exodia M 64 GB | 8–10 € | Antecedente, no SSD confirmado |
| Unidad 128 GB | 22,39 € | Evaluada, no consta compra |
| Unidad 256 GB | 39,59 € | Evaluada, no consta compra |
| Adaptador mSATA USB 3.0 para 30 × 30 / 30 × 50 mm | No recuperado | Alternativa evaluada |

[Anuncio mSATA compartido](https://a.aliexpress.com/_EGA8FK2). Precios no acumulativos; coste total desconocido.

Modelos exactos de pantalla, placa, conector, EJECT, iluminación, difusor, fijaciones y material pendientes. Hub USB y mecanismo de expulsión por definir.

## 10. Recepción y validación del SSD

Registrar marca/modelo/enlace, capacidad anunciada y detectada, controlador, interfaz, dimensiones del cuerpo, saliente del conector, masa, temperatura, rendimiento sostenido, errores y compatibilidad Bazzite. Medir con calibre y fotografiar con escala. Pruebas destructivas solo con autorización y sin datos importantes.

Véanse [estado](PROJECT_STATUS.md) y [especificación](DESIGN_SPECIFICATION.md).

## 11. Presupuesto electrónico orientativo

OLED 6–12 €, ESP32-C3 2–4 €, LED 1–3 €, pulsador 0,50–1,50 €, cableado 1–2 €. Total 10,50–22,50 €, sin hub ni mecanismo de expulsión. Estimaciones no verificadas comercialmente.

## 12. OLED seleccionada (D12, 2026-12-04)

OLED azul 2,23 pulgadas, 128 × 32, SSD1305, SPI de fábrica, nivel de trabajo indicado 3,3 V. Pinout observado: GND, VCC, CLK, DIN, RES, D/C, CS. Precio anunciado 7,79 € + 4,15 € envío = 11,94 €. Compra no confirmada. Fuente: capturas y plano aportados por el usuario; [búsqueda AliExpress](https://es.aliexpress.com/w/wholesale-OLED-2.23-128x32-Blue-SSD1305-Module.html), no ficha individual. Propuesta GPIO: CLK 4, DIN 6, RES 3, D/C 5, CS 7; LED 0 mediante etapa de potencia adecuada, EJECT 1. Verificar placa ESP32-C3, alimentación, corriente y pinout antes de conectar.
