# v0.8.4 · Base negra inferior 02

La base 02 se libera para imprimir y montar como referencia física. El frontal RC2, su unión, la cubeta gris 01, el difusor 04 y la guía asimétrica 05 se reutilizan sin cambios. No necesitas repetir la prueba con calzos ni posicionar el servo antes de imprimir la base.

## Orden de impresión

1. **[Base negra 02](STL/02_inferior_negra.stl)**, una unidad. Anycubic Kobra X: plano tal como viene en el STL, 100 % y en mm, sin soportes. Punto de partida con boquilla de 0,4 mm y perfil calibrado: PLA/PLA+ negro mate, capa 0,20 mm, 4 perímetros, 5 capas superiores e inferiores, 20–25 % de relleno. Brim exterior de 5–7 mm si se levantan las esquinas. Comprueba en la vista previa los rebajes de tornillo por debajo, las rejillas y las dos ranuras de brida.
2. **[Separador de montaje 13](STL/13_separador_montaje_x4.stl)**, cuatro copias de un solo STL, planas y sin soportes. Altura 11 mm, diámetro 10,8 mm y paso nominal Ø3,65 mm. Solo sustituyen temporalmente los cuatro apoyos del zócalo 03 para reproducir su altura. No sustituyen el zócalo ni sus apoyos del frontal, aletas LED o salida de cable. Si ya tienes un 03 de 11 mm úsalo de referencia **en vez de** los separadores, no además de ellos.

[OpenSCAD editable 02](OpenSCAD/02_inferior_negra.scad) · [OpenSCAD editable 13](OpenSCAD/13_separador_montaje_x4.scad) · [Base renderizada](Renders/08_Base_negra_02.jpg) · [Despiece con separadores](Renders/09_Base_02_montaje_con_separadores.jpg). Para editar los parámetros, descarga también `OpenSCAD/carcasa_RC2_congelada.scad` y mantenlo junto a los dos archivos.

## Primer montaje en seco

1. Atornilla el chasis gris plano a los **cuatro apoyos interiores** de 02 (patrón 104 × 76 mm) y presenta el puente gris con sus torres. Sin cartucho, servo, pestillo, hub ni alimentación. Comprueba que las cabezas de los tornillos queden dentro de sus rebajes; no alargues o fuerces un tornillo que toque fondo.
2. Pon el difusor sobre 02 y un separador sobre cada uno de los **cuatro orificios exteriores** del difusor. Luego baja la cubeta con su guía, centrada sobre los separadores. Para esta primera comprobación basta apoyarla, sin tirar de ella con tornillos. Si el puente impide llegar a los cuatro apoyos, **no aprietes ni cortes**: el primer punto de contacto es lo que hay que identificar.
3. Si llega a los cuatro apoyos, prueba el conjunto con el frontal RC2 y sus retenedores. Los M3 × 25 de cabeza baja previstos para cerrar van desde debajo por los orificios exteriores; comprueba el asiento y enrosca solo a mano, sin usar el tornillo para cerrar una separación. Con los separadores, no levantes ni transportes el conjunto montado.

## Qué se ha comprobado

- La base conserva el STL del diseño RC2: 180 × 126 mm, suelo de 5 mm y cuatro apoyos del chasis a Z7. Mantiene ventilación, alivios de cabezas M3 del soporte UGREEN y ranuras para la brida trasera. La geometría reexportada con el OpenSCAD de esta rama tiene los mismos 7.436 triángulos de superficie a 0,00001 mm. Ambas piezas nuevas en el lote se verificaron como mallas cerradas, de un solo sólido y con Z mínimo 0.
- 69 comprobaciones de pares de mallas nominales sin solapes por encima de 0,035 mm³ en Blender, más un control positivo de 800 mm³. Incluyen base, chasis, puente, torres, frontal, cubierta, difusor, separadores y comprobaciones de referencia con zócalo y hub nominal. Véase [informe de encaje CAD](Validacion/encaje_base_CAD.json). No son prueba de impresión ni de encaje de las piezas físicas: el roce observado entre puente y cubierta sigue pendiente. Cables, clavijas y tornillería real no están incluidos en esa simulación.
- El zócalo final 03, la cuna UGREEN 06 y el desbloqueo siguen pendientes. No se perfora 02 ni se añade ninguna fijación a ciegas: si hace falta ajuste, la primera opción es un **soporte desmontable y ranurado en el chasis**. Tras comprobar el montaje se decidirán posición y recorrido del servo y del pestillo, y el acceso de emergencia se diseñará preferentemente en el zócalo 03. No usar la maqueta como cierre definitivo.
