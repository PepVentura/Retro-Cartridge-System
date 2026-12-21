# v0.8.4 · validación y cambios frente a v0.8.3 RC2

> Actualización: [base 02 y separadores temporales](BASE_02_MONTAJE.md), con su validación CAD separada. No se ha comprobado el cierre físico.

## Validado físicamente

Pep confirmó el 16 de diciembre que las cuatro piezas de prueba (dos probetas y dos retenedores) pasaron el encaje en su frontal v0.8.2 RC2. La unión y el frontal no se editan. La cubierta 01, el difusor 04 y los STL 07, 08, 09 y 10 de este lote son los mismos **byte a byte** que los del ZIP v0.8.3 RC2. Pep confirmó después que la cubierta y el difusor están impresos y que la guía asimétrica funciona. Eso no confirma el margen físico al insertar un cartucho al revés ni el alojamiento completo.

## Comprobado en digital

- La nueva guía recupera las dos llaves desiguales del perfil histórico v0.5. Conserva los cuatro anclajes y el eje de inserción. Las llaves suben dentro del hueco existente sin recortar la cubierta. La orientación del Kingston corresponde a X+23 (USB-A); X−23 queda como posición prevista para USB-C. Un futuro cartucho USB-C solo será compatible si conserva esta interfaz de carcasa y llaves; no se ha ensayado un cartucho USB-C real.
- OpenSCAD verificó la guía contra la cubierta: solo contacto de apoyo en los cuatro anclajes, sin solape volumétrico. Las dos reservas nominales de los conectores del puente no intersectan la cubierta, la guía ni el conjunto nominal cuna/hub de canto.
- Se usó el SCAD Kingston v1.0 RC2, carcasa y tapa, no un rectángulo genérico. En 11 alturas del borde de entrada de la carcasa, Z58 a Z76, no dio ningún choque guía/cartucho al derecho. Al invertirlo 180° manteniendo el conector hacia abajo, a Z74,5 aún no chocaba y a Z74 ya intersectaba las dos llaves. La detención nominal queda entre ambas cotas. Es un ensayo estático de inserción recta; no incluye holguras de fabricación, inclinación ni herrajes metálicos.
- **Margen antes de tocar USB:** con el plano de contacto nominal en Z68 quedan aproximadamente 6 mm desde la cota conservadora de tope Z74 hasta el puerto. Para conservar 1 mm de margen, si el puerto está a 8 mm bajo el techo, la punta del conector no debe sobresalir más de 5 mm por debajo del plástico. Si el puerto queda más alto, reduce ese máximo en la misma diferencia. Mide ambos en el equipo antes de usarlo con USB conectado. Las pruebas CAD no certifican ese margen físico.
- 7 STL revisados: uno por pieza, todos cerrados, sin caras degeneradas y con la cara de impresión en Z0. Los JSON conservan recuentos, medidas y resultados. No se incluye G-code ni se ha probado un laminador o materiales reales.

## Pendiente, sin bloquear la cubierta ni el difusor

- Desbloqueo desde el exterior con tapa desmontable y mecanismo que funcione con servo agarrotado, no solo apagado. Definir recorrido y tamaño después de medir el pestillo en posición real. La base 02 se libera para montaje en seco. Zócalo 03 y desbloqueo final siguen pendientes.
- Montaje en seco, altura de la clavija Kingston y posición real del USB del puente. Comprobación de las clavijas y curvatura del CM195 en la posición de canto. Validación térmica, óptica y prueba completa de expulsión.
- La cubierta, el frontal y la banda translúcida quedan fuera de cualquier recorte del sistema de desbloqueo. Si hace falta ajuste superior de la entrada, se hace en la guía atornillable; el cableado se ajusta mediante su recorrido o la cuna.

## Referencias recuperadas sin fusionar

Se comparó `docs/hardware-v07` (53f4dc942a353c1b87122df2812d5728de142cb3) con la rama v0.8.3 RC2: 16 commits del lado documental, siete archivos en el diff (README raíz, cuatro documentos, README y SCAD del Kingston). Se recuperaron el Kingston congelado y las decisiones aplicables sobre interfaces y mantenimiento; no se hizo un merge ni se sustituyeron los archivos previos. Perfil de referencia: `interfaz.scad` del banco v0.7.1, definición de interfaz v0.5. El nuevo trabajo está en `hardware/rcs-v084-carcasa`, con `main` y la rama anterior intactas.
