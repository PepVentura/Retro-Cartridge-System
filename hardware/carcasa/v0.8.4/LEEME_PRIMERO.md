# Game Modules · v0.8.4 · lote de impresión anticipada

**La base negra 02 va primero.** Consulta la [guía de impresión y primer montaje](BASE_02_MONTAJE.md). La cubeta gris y el difusor ya están impresos, y Pep confirmó el funcionamiento de la guía. Se conserva la unión del frontal RC2 validada con las cuatro probetas del 16/12/2026.

| Orden | Archivo o pieza | Estado |
|---|---|---|
| 1 | [`02_inferior_negra.stl`](STL/02_inferior_negra.stl) | Lista para imprimir y montar como referencia. Encaje físico completo pendiente. |
| 2 | [`13_separador_montaje_x4.stl`](STL/13_separador_montaje_x4.stl) | Cuatro separadores temporales de 11 mm si no se dispone de zócalo. |
| Reutilizar | `01_superior_gris.stl`, `04_difusor_translucido.stl` | Ya impresos, mismas geometrías. |
| Reutilizar | `05_guia_asimetrica.stl` | Funcionamiento físico confirmado por Pep; el margen del USB al insertar invertido es una validación aparte. |
| Reutilizar | Retenedores `07/08` | Se conserva su geometría; no se montan las probetas `09/10`. |
| En espera | Zócalo 03, cuna UGREEN 06 y salida | No imprimir todavía. El bloqueo, el acceso manual y los cables se resolverán sobre el montaje real. |

## Imprimir y montar por etapas

- **Kobra X:** milímetros, escala 100 %. Conserva la orientación de los STL. Usa tu perfil de PLA calibrado con boquilla 0,4 mm. Para la cubierta, punto de partida: capa 0,20 mm, cuatro paredes, cinco capas de cierre, 18–22 % de relleno; revisa puentes, cuatro postes y borde frontal en el laminador. No añadir soportes sobre las caras de encaje. Si las esquinas levantan, brim exterior de 5–7 mm.
- **Difusor:** PLA+ translúcido, plano, 0,20 mm, dos o tres paredes, rectilíneo al 100 %. No doblar el anillo. Su aspecto encendido en el render es ilustrativo.
- **Guía:** 0,20 mm, cuatro paredes, 25–30 %, el marco plano sobre la cama y las dos llaves hacia arriba. Se atornilla por dentro de la cubierta con los cuatro M2,5 existentes. No fuerces un tornillo que toque fondo. Mirando el frontal, la llave más larga queda a la izquierda; el Kingston USB-A apunta a X+23 (derecha).
- **No repetir la prueba de funcionamiento de la guía.** Para la futura comprobación independiente de margen USB, no insertes el cartucho invertido con el puente y los conectores reales montados.
- **Frontal:** conserva la pieza ya impresa completa. Entra por detrás y apoya en el labio, con los retenedores 07/08. La prueba física fue en ambos cantos; el asentamiento del conjunto completo sigue pendiente.

El OpenSCAD común de esta entrega es `OpenSCAD/modelos_v084.scad`; los wrappers numerados permiten cargar una pieza directamente. `carcasa_RC2_congelada.scad` es la dependencia exacta del diseño anterior, **no una lista de piezas liberadas**. Los renders son de CAD; el despiece inicial muestra el primer lote y no representa un sistema cerrado.

- [Comprobaciones y cambios](VALIDACION.md)
- [Plan de desbloqueo y cableado](PLAN_DESBLOQUEO_Y_CABLES.md)
