# RCS v0.8.5 · torretas originales de 44 mm y zócalo de 21 mm

**Lote para montaje en seco.** Solo se imprimen las dos referencias de la tabla. Según la [aclaración de la incidencia #18](https://github.com/PepVentura/Retro-Cartridge-System/issues/18), se acortan las dos torretas originales; no se usan pilares independientes. El ensayo físico comunicado por Pep el 22/12/2026 comprobó que el cartucho entra y que queda espacio para el bloqueo. No confirma el asiento eléctrico en el USB ni la fijación definitiva del mecanismo.

| Orden | STL | OpenSCAD | Cantidad |
|---|---|---|---:|
| 1 | [Torreta de 44 mm](STL/01_torreta_44mm_x2.stl) | [Editable](OpenSCAD/01_torreta_44mm_x2.scad) | 2 |
| 2 | [Zócalo negro de 21 mm](STL/03_zocalo_negro_21mm.stl) | [Editable](OpenSCAD/03_zocalo_negro_21mm.scad) | 1 |

[Conjunto montado](Renders/01_Conjunto_v085.jpg) · [Despiece](Renders/02_Despiece_v085.jpg) · [Decisiones y comprobaciones](VALIDACION.md). Los renders salen de las mallas reales. El cartucho del render está presentado en la guía, no conectado. Para editar el zócalo, conserva la estructura del repositorio: usa el [SCAD congelado de v0.8.4](../v0.8.4/OpenSCAD/carcasa_RC2_congelada.scad) como dependencia.

## Cubeta gris con guía integrada

Pep confirmó que funciona la probeta el 23/12/2026. La [cubeta completa con la guía integrada](CUBETA_GUIA_INTEGRADA.md) sustituye la anterior **solo si se va a reimprimir la parte gris**. Conserva la unión del frontal RC2, las rejillas y el perfil exterior. No imprimir una guía separada para esta cubeta. Las torretas y el zócalo no cambian.

## Impresión en Anycubic Kobra X

- STL en milímetros, escala 100 %, en la orientación incluida: torretas tumbadas sobre su pared larga y zócalo plano con su cara inferior en la cama. Punto de partida con boquilla 0,4 mm y perfil de PLA/PLA+ calibrado: capa 0,20 mm, 4 perímetros y 5 capas superiores e inferiores.
- **Torretas:** imprime una primero; mide 44 mm de altura total, de cara exterior a cara exterior y preséntala bajo el puente para comprobar que coinciden sus dos pasos. Si ajusta, imprime otra copia idéntica (no espejar en el laminador). Usa 25–30 % de relleno, revisa los pequeños puentes de los taladros horizontales y empieza sin soportes en esos pasos. Si un tornillo no entra, no lo fuerces.
- **Zócalo:** 20–25 % de relleno en las zonas donde lo solicite el laminador. Revisa la primera capa, ventilación, ventana de cable y apoyos interiores del frontal. Si estos últimos generan voladizos sin apoyo, usa soporte localizado y retíralo sin alterar el asiento del RC2. Brim exterior de 5–7 mm si se despegan esquinas. No hay G-code validado.

## Montaje en seco, sin taladrar la base

1. **Interior:** apoya las **dos torretas** directamente sobre el suelo plano de la base negra, sin chasis ni separadores. Pon una a cada lado con las paredes largas hacia fuera y los lados abiertos hacia el centro: una queda girada 180° respecto a la otra en planta. Presenta el puente encima alineando sus cuatro taladros existentes. Tomando X desde el centro y Y positivo hacia atrás, los ejes son X ±60 mm y Y −8/+22 mm. La base actual no tiene esos cuatro alojamientos; solo presenta las piezas, sujetándolas lateralmente si hace falta, sin calzar por debajo ni hacer fuerza con el cartucho.
2. **Exterior:** sobre la base coloca el difusor de 2 mm, el zócalo de 21 mm y la cubeta gris con la guía y el frontal RC2 originales. Comprueba que las piezas apoyan sin tirar de ellas con tornillos. No se combinan con el zócalo antiguo ni con los separadores 13. El difusor debe quedar sin deformar.
3. **Primera comprobación:** sin alimentación ni servo, presenta el Kingston al derecho. Si se detiene, no lo fuerces ni recortes la guía. Lo siguiente es comprobar cuánto separa la cara USB del cartucho de la cara real del conector, con ambos medidos en el conjunto montado.

El futuro anclaje es directo con tornillos e insertos en la base definitiva. Cada plataforma inferior tiene dos pasos para atornillar desde la cavidad de la torreta a los futuros insertos de la base. El puente se monta después. Presenta la cabeza del tornillo por el lado abierto y comprueba el acceso de la herramienta con el puente quitado. El acceso axial pasa por los agujeros superiores; no ensanches estos agujeros para que entre una punta sin comprobar primero el herraje. No se fija longitud de tornillo, diámetro exterior ni profundidad de inserto. El paso nominal del puente procede de la v0.7.2; comprueba el tornillo real. La unión exterior gana 10 mm de apilado: no reutilices a ciegas los tornillos exteriores de v0.8.4 ni los uses para arrastrar la tapa. Mide la longitud necesaria y el fondo útil del poste antes de cerrar.

**Resultado exterior nominal: 180 × 126 × 86 mm, +10 mm frente a los 76 mm anteriores.** El difusor, la base, la cubeta y el frontal conservan sus propios espesores y geometrías; la cubeta y el frontal suben juntos 10 mm.

El portatiras LED de 9 × 1 mm queda pendiente, según la [incidencia #18](https://github.com/PepVentura/Retro-Cartridge-System/issues/18). Las aletas existentes del zócalo no son un soporte definitivo validado.
