# RCS v0.8.3 RC2 · comprobaciones del 15 de diciembre

## Comprobado en digital

- **Frontal v0.8.2 RC2 sin cambios.** La ventana recta de la carcasa exterior RC1 medía 156 mm entre labios y el frontal mide 160 mm en la zona ancha. La revisión exterior RC2 separa el paso visual del alojamiento: ahora hay inserción posterior en un rebaje con 0,40 mm de juego nominal por lado, labio frontal y cuatro retenedores desmontables. Dos patas bajas del zócalo estabilizan la parte negra independiente. Las dos probetas recortan directamente ese modelo.
- **Hub UGREEN CM195 de canto.** La propuesta plana se solapaba con los pies de ambas torres del puente; la versión entregada se apoya atrás, con dos fijaciones existentes y puertos hacia arriba. El cable fijo tiene salida en el extremo de la cuna y por el hueco posterior del zócalo. La envolvente nominal del hub se comprobó como un bloque de 130 × 11 × 35 mm en esta orientación.
- **Envolvente nominal:** 180 × 126 × 76 mm. Apilado exterior nominal: suelo de 5 mm (resaltes internos hasta 7 mm), difusor de 2 mm, zócalo de 11 mm y cubierta de 58 mm.
- **Mallado:** 11 STL exportados con OpenSCAD 2021.01, todos sobre Z=0, con un único componente, orientación coherente y sin bordes abiertos, aristas no manifold ni triángulos degenerados según el análisis con vértices redondeados a 10⁻⁵ mm.
- **Montaje:** 67 comparaciones booleanas en 14 escenarios sobre los STL finales con Blender 4.3.2, sin solapes por encima de 0,035 mm³. Incluyen el panel real en asiento y una aproximación por pasos, sus retenedores, el apilado exterior, la guía, el paso del cartucho nominal, el chasis existente, puente, torres y cuna. Se permiten contactos entre caras de apoyo. Son comprobaciones estáticas y en posiciones muestreadas, no un ensayo del montaje real.
- **Renders:** los originales de montaje y despiece proceden de los mismos STL de entrega más el frontal de referencia intacto. Los colores y el efecto azul sirven para visualizar el material y no son una predicción de iluminación.

| STL | Bounding box (mm) | Triángulos |
|---|---:|---:|
| `01_superior_gris.stl` | 180 × 126 × 58 | 5424 |
| `02_inferior_negra.stl` | 180 × 126 × 7 | 7436 |
| `03_zocalo_negro.stl` | 180 × 126 × 11 | 1628 |
| `04_difusor_translucido.stl` | 180 × 126 × 2 | 1088 |
| `05_guia_cartucho.stl` | 121 × 29 × 4 | 728 |
| `06_cuna_UGREEN_CM195.stl` | 135 × 21,4 × 8,665 | 1180 |
| `07_retenedor_der_x2.stl` | 8,5 × 6,8 × 7,05 | 184 |
| `08_retenedor_izq_x2.stl` | 8,5 × 6,8 × 7,05 | 184 |
| `09_probeta_frontal_der.stl` | 11,05 × 14,3 × 15,2 | 224 |
| `10_probeta_frontal_izq.stl` | 11,05 × 14,3 × 15,2 | 224 |
| `11_probeta_salida_USB.stl` | 26 × 2,8 × 11 | 28 |

Los números son nominales y no incluyen espesores de adhesivo, deformaciones ni tolerancias de la impresora. Las comprobaciones exportadas están en `Validacion/mallas.json` y `Validacion/montaje_CAD.json`.

## Pendiente en la Kobra X y en la base real

1. Confirmar con probetas la entrada, retención y alineación de las dos piezas del RC2. Revisar la primera capa y el laminado de cada STL antes de imprimir. No se ha generado ni validado G-code.
2. Presentar los conectores, el cable OLED, la tuerca del pulsador EJECT y las clavijas del hub: comprobar acceso y radio de giro. Las mallas digitales no incluyen esos accesorios en su forma real.
3. Probar en seco y sin alimentación la inserción con el cartucho de Pep, el recorrido del pestillo y la alineación con el USB. No se ha validado la expulsión segura ni el bloqueo motorizado.
4. Valorar adherencia, calentamiento y continuidad óptica del difusor con las tiras y el PLA+ translúcido reales. No se realizó una prueba eléctrica ni de carga.

## Referencias de revisión

Se conservaron el concepto v0.1, el frontal v0.8.2 RC2 con su rebaje corregido, el patrón de chasis v0.7.1, el puente y torres v0.7.2, la probeta UGREEN y la maqueta de carcasa exterior v0.8.3 RC1. La cuna, guía, herrajes impresos y cuatro piezas exteriores de esta revisión son entregables nuevos. La rama de trabajo es `hardware/rcs-v083-carcasa-rc2`. No se modifica la rama `main`, el frontal, el software de Bazzite ni el firmware.
