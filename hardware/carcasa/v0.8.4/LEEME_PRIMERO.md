# Game Modules · v0.8.4 · lote de impresión anticipada

**Empieza por la cubierta gris 01** si quieres aprovechar las horas de impresora. Es el mismo STL que en la v0.8.3 RC2. También queda liberado el difusor 04. La unión del frontal RC2 y sus retenedores quedan congelados: Pep confirmó el encaje de las cuatro piezas de prueba el 16/12/2026.

| Orden | Archivo o pieza | Estado |
|---|---|---|
| 1 | `01_superior_gris.stl` | Lista para imprimir, misma geometría; techo hacia la cama. |
| 2 | `04_difusor_translucido.stl` | Listo para imprimir, sin cambios. No se cortará por el desbloqueo. |
| 3 | `05_guia_asimetrica.stl` | Lista como **pieza de prueba**, desmontable; no certificada para enchufar un cartucho todavía. |
| Reutilizar | `07–10` | Mismas geometrías. Los retenedores probados se conservan; las probetas no se montan en el conjunto final. |
| En espera | Inferior 02 y zócalo 03 | No imprimir todavía. El acceso manual se resolverá solo en negro, sin cambiar el frontal, la cubierta ni el difusor. |
| En espera | Cuna UGREEN 06 y salida 11 | Comprobar clavijas, curvatura y recorrido de cable. 11 sigue siendo una galga de la versión anterior, no una confirmación de la salida definitiva. |

## Imprimir y montar por etapas

- **Kobra X:** milímetros, escala 100 %. Conserva la orientación de los STL. Usa tu perfil de PLA calibrado con boquilla 0,4 mm. Para la cubierta, punto de partida: capa 0,20 mm, cuatro paredes, cinco capas de cierre, 18–22 % de relleno; revisa puentes, cuatro postes y borde frontal en el laminador. No añadir soportes sobre las caras de encaje. Si las esquinas levantan, brim exterior de 5–7 mm.
- **Difusor:** PLA+ translúcido, plano, 0,20 mm, dos o tres paredes, rectilíneo al 100 %. No doblar el anillo. Su aspecto encendido en el render es ilustrativo.
- **Guía:** 0,20 mm, cuatro paredes, 25–30 %, el marco plano sobre la cama y las dos llaves hacia arriba. Se atornilla por dentro de la cubierta con los cuatro M2,5 existentes. No fuerces un tornillo que toque fondo. Mirando el frontal, la llave más larga queda a la izquierda; el Kingston USB-A apunta a X+23 (derecha).
- **Ensayo seguro de la guía:** antes de poner el puente USB, presenta el Kingston al derecho en la guía montada. Debe bajar sin forzarlo. Dale media vuelta manteniendo el conector hacia abajo; debe detenerse. Luego, sin conectar la alimentación, compara la protrusión metálica y la altura del puente como indica el informe. No intentes comprobar que el USB «toca o no toca» introduciéndolo invertido sobre los conectores reales.
- **Frontal:** conserva la pieza ya impresa completa. Entra por detrás y apoya en el labio, con los retenedores 07/08. La prueba física fue en ambos cantos; el asentamiento del conjunto completo sigue pendiente.

El OpenSCAD común de esta entrega es `OpenSCAD/modelos_v084.scad`; los wrappers numerados permiten cargar una pieza directamente. `carcasa_RC2_congelada.scad` es la dependencia exacta del diseño anterior, **no una lista de piezas liberadas**. Los renders son de CAD; el despiece incluye solo lo que se ha comprobado en este lote y no representa un sistema cerrado.

- [Comprobaciones y cambios](VALIDACION.md)
- [Plan de desbloqueo y cableado](PLAN_DESBLOQUEO_Y_CABLES.md)
