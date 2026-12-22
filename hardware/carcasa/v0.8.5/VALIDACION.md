# Decisiones y validación · v0.8.5

## Confirmado por Pep en su prueba física, 22/12/2026

Pilares de 44 mm sobre base, zócalo de 21 mm, entrada del cartucho y espacio para el bloqueo. Esto no es una prueba física de estos dos STL nuevos, ni demuestra enchufe completo, fijación con insertos o desbloqueo.

Decisiones: cuatro apoyos según patrón existente del puente, sin chasis intermedio ni separadores; fijación directa futura en la base negra mediante tornillos e insertos. Conservar puente, frontal v0.8.2 RC2 y su unión, cubeta gris, difusor de 2 mm y, en este lote, la guía existente. Usar la base 02 impresa como banco de montaje, sin rediseño ni reimpresión.

## Comprobación CAD

- Referencias en GitHub: [zócalo original de 11 mm](../v0.8.3/OpenSCAD/03_zocalo_negro.scad), [geometría RC2 congelada](../v0.8.4/OpenSCAD/carcasa_RC2_congelada.scad), STL 01, 02, 04 y 05 de v0.8.4 y cartucho Kingston RC2 usado en su validación. El puente de taller v0.7.2 se verificó contra el SCAD/STL de referencia que se usó para las comprobaciones anteriores; no estaba en la rama GitHub y no se reemplaza ni se publica como pieza nueva. Ancho de puente 140 mm, profundidad 44 mm, espesor 4 mm; cuatro pasos nominales Ø3,4, X ±60, Y −8/+22. El nuevo pilar conserva ese paso y usa Ø16 de apoyo, como el ancho nominal de las torres anteriores. No se prescribe longitud ni geometría de insertos.
- Zócalo: se conservan huella de 180 × 126 mm, chaflanes, espesor nominal lateral de 2,8 mm y cuatro pasos de cierre. Crece la franja negra y suben 10 mm el asiento del frontal y la salida superior del cable; las aletas inferiores permanecen junto al difusor. El asiento superior de la cubeta pasa de Z18 a Z28. Base Z0–5, difusor Z5–7, zócalo Z7–28, techo Z86. El puente nominal apoya en Z49 y su cara superior queda en Z53; **Z53 no es la cara USB de un conector real**.
- OpenSCAD y [auditoría de mallas](Validacion/mallas.json): 2 STL, ambos cerrados, un componente por archivo, sin aristas abiertas o no manifold, ni caras degeneradas. Dimensiones 16 × 16 × 44 mm y 180 × 126 × 21 mm, con cara de impresión en Z0.
- [Comparaciones booleanas en Blender](Validacion/encaje_CAD.json): sin solapes relevantes por encima de 0,035 mm³ entre las dos piezas prioritarias y base, difusor, puente, cubeta y frontal de referencia; se incluyeron retenedores, guía y un calibre digital en los cuatro pasos del puente. Control positivo de 800 mm³.
- **Límite detectado al insertar el Kingston:** las siete poses estáticas nominales con la cara plástica inferior entre Z57 y Z86 pasaron sin solape. A Z56,75 y Z53,02 la guía interfiere con el final de las ranuras laterales del cartucho CAD. La geometría da Z≈56,88 como límite teórico (extremo superior de la llave Z≈85,88 menos ranura de 29 mm). El arte del conjunto representa Z57,25, no una conexión eléctrica. Dado que el ensayo de Pep sí confirmó introducción, no se cambian piezas impresas ni se da por hecho que esté al tope real: queda por medir el USB montado y la posición alcanzada sin presión. No se ha medido el juego lateral o la resistencia real.

## Siguiente orden, una vez comprobados estos STL

1. Montar y alinear los USB reales, verificar asiento y ruta de cables.
2. Fijar posición del servo y del pestillo y comprobar desbloqueo mecánico con el servo bloqueado, sin corriente. Ninguno está validado.
3. Diseñar la fijación abierta y desmontable del hub UGREEN, con acceso a todos los conectores y holgura de cables. No se decide ahora horizontal o de canto.
4. Situar microinterruptores.
5. Situar ESP32 y Pololu.
6. Distribuir cableado e iluminación LED.
7. Determinar todos los puntos y datos de tornillos e insertos.
8. Diseñar e imprimir la base negra definitiva.
