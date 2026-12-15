# Impresión y montaje · Game Modules v0.8.3 RC2

## 1. Kobra X

Importa los STL en milímetros, escala 100 %. Conserva la orientación suministrada; el laminador puede centrarlos en la cama. Parte de tu perfil PLA o PLA+ que ya esté calibrado. No se entrega G-code, ni se ha probado tu perfil de laminado.

| Pieza | Punto de partida con boquilla 0,4 mm |
|---|---|
| Probetas y retenedores | 0,20 mm; 4 perímetros; 20–25 %; sin soportes de partida. Para la prueba del frontal, usa el mismo ajuste de compensación de primera capa que en la cubierta. |
| Inferior y zócalo | 0,20 mm; 4 perímetros; 5 capas superior/inferior; 20–25 %. Planos. Comprueba los alojamientos de cabeza del suelo; aplica brim exterior si levanta las esquinas. |
| Superior gris | 0,20 mm; 4 perímetros; 5 capas; 18–22 %. Techo sobre la cama, sin rotar. Brim exterior de 5–7 mm si tu PLA lo necesita. En vista por capas, comprueba los cuatro postes, el borde frontal, las ranuras de ventilación y los huecos de los retenedores. Usa soporte localizado solo si aparecen extrusiones aisladas o puentes que tu perfil no resuelva. No rellenes con soporte las caras de encaje. |
| Difusor | Imprime plano, 0,20 mm; 2–3 perímetros, patrón rectilíneo al 100 % y velocidad de perímetros moderada. Prueba primero el efecto con la tira fuera de la caja. La pieza es un anillo completo; no hay que doblarla. |
| Guía y cuna | 0,20 mm; 4 perímetros; 25–30 %. Planas según STL. Revisa las ventanas para bridas y los alojamientos de tuerca. |

No añadas compensación dimensional a ciegas: si hay rebaba de primera capa, retírala de la probeta o modifica su laminado antes de tocar nada del frontal impreso. Apunta qué lado falla y cuánto; la pieza grande usa las mismas cotas que la probeta.

## 2. Unión del frontal RC2

1. Imprime **09 y 10**, y un retenedor de cada mano. Las probetas son recortes de las zonas de fijación bajas del modelo superior, no una versión reducida del frontal. Están identificadas mirando desde el frente (izquierda del emblema y derecha del EJECT).
2. Presenta cada recorte sobre su canto exterior, aproximadamente a media altura de la zona recta inferior del frontal: **18 mm por encima del origen del panel**, o unos **21 mm desde la arista más baja** del panel negro. El panel entra **por detrás**, apoya en el labio, y la pestaña del retenedor toca su cara posterior. El depósito tiene **0,40 mm de holgura lateral por lado**; no lo fuerces ni lo presentes desde fuera.
3. Atornilla desde el interior con M2,5 × 6. El tornillo corta su rosca en el plástico; no uses atornillador eléctrico. El retenedor debe detener el panel sin deformarlo. Si queda un pequeño juego, usa un calce blando fino sobre la pestaña (máximo inicial 0,2 mm), no entre las dos piezas del RC2.
4. En la cubierta grande, monta OLED y pulsador EJECT en el frontal existente tal como estaban previstos. Introduce el frontal desde dentro con la orientación del render y coloca dos retenedores de cada lado. Pasa los cables sin tirar de los conectores ni tapar la apertura de la pantalla.

## 3. Base, guía, chasis y cuna

**Tornillería de partida (comprobar longitud real):**
- Carcasa completa: 4 × M3 × 25 de cabeza baja, Ø de cabeza hasta 7 mm, desde abajo. La punta entra en los postes de la cubierta; el difusor no se rosca.
- Chasis: 4 × M3 × 16 y arandelas/tuercas M3 adecuadas; patrón existente **X ±52 / Y ±38 mm**. Al elegir tuerca y arandela comprueba que no aumentan el apoyo del chasis ni sobresalen debajo de la base.
- Hub: 2 × M3 × 8 de cabeza baja y 2 tuercas M3 delgadas, planas de 5,5 mm entre caras y hasta 2,45 mm de espesor. Utiliza **X ±30 / Y +32 mm** del chasis. La cabeza queda debajo del chasis y la tuerca va enrasada en la cuna. Se coloca antes de atornillar el chasis a la base.
- Guía y frontal: 4 × M2,5 × 6,5–7 para la guía y 4 × M2,5 × 6 para el frontal, de cabeza baja. Con los de 7 mm en la guía, añade una arandela fina si la punta toca fondo. No acortes la distancia al techo apretando contra fondo.
- Dos bridas reutilizables de 3–5 mm o cintas finas para el hub. Brida de alivio de tracción en salida USB. No pegues el hub.

1. Coloca el **suelo negro** sobre una mesa y presenta el chasis sobre sus cuatro resaltes (cara inferior del chasis a **Z = 7 mm**). Las entradas inferiores de aire quedan por delante y detrás de su planta; no las tapes con patas continuas.
2. **Cuna UGREEN:** colócala al fondo y pon el CM195 de canto, boca de puertos hacia arriba. En planta, el eje largo del hub sigue transversal (X); la diferencia respecto al boceto inicial está en el giro de 90° sobre su eje largo. Esto libera el pie de las dos torres. El alojamiento conserva los **131 × 36 mm interiores** de la pieza que probaste como **longitud × altura libre**; la cuna toma esos 36 mm en vertical y su asiento tiene **11,8 mm libres** entre pestañas para los 11 mm de espesor nominal. Los extremos están abiertos por el centro para el cable. Coloca las cintas al lado de los conectores, no encima. Sujeta con solo la tensión necesaria.
3. Sitúa torres y puente. Reserva una curva holgada para los cables USB; la prueba digital usa el puente y las torres, pero no la forma de tus conectores, su funda ni el cable curvado. Con las puertos del hub hacia arriba hay unos 23 mm nominales hasta el techo en la zona del hub. Prueba tus conectores reales en seco; si una salida recta no deja curvar el cable, usa una clavija acodada que no tape las tomas vecinas.
4. Atornilla la **guía horizontal** al interior de la cubierta, centrada sobre la ranura. Luz nominal **105,6 × 17,4 mm**, frente a la envolvente nominal del cartucho de **104 × 16 mm**. El chaflán queda hacia la ranura superior. Las ranuras de tornillo admiten corrección pequeña en Y; presenta el cartucho **sin forzarlo y sin alimentación**. La guía es simétrica para no estrechar los 104 mm con llaves incompatibles; orienta el cartucho según la posición de su USB con respecto al puente. **No sustituye al bloqueo ni evita por sí sola la inserción invertida.**
5. Presenta el mecanismo de pestillo completo y el elevador validado en banco. Recorre el movimiento manual, sin alimentar, con un cartucho de prueba. Confirma la altura del puente, la punta de los conectores y la accesibilidad de EJECT antes de cerrar. La posición final y la carrera del pestillo no se dan por validadas.
6. Apila **inferior → difusor → zócalo negro → cubierta gris**, con los orificios M3 en eje. El hueco del USB está en la parte trasera del zócalo, aproximadamente a X +52 mm al mirar desde el frente. Con la cubierta quitada, deposita el cable en el paso de **19 mm de ancho**, abierto por arriba; no hace falta hacer pasar la clavija. Al cerrar, quedan **10,2 mm de altura libre nominal**; comprueba el cable y su curva y sujétalo a las ranuras de la base sin pinzarlo. Aprieta los M3 por igual y a mano.
7. Para probar iluminación, coloca tiras cortas sobre las aletas internas, LEDs mirando a la banda y el borde inferior de la tira en torno a Z = 5,3 mm. La configuración admite las tiras de hasta 9 mm de la referencia. La tira no debe sostener ni tocar de forma que empuje el difusor; prueba antes de cortar o pegar. El brillo y la continuidad en las esquinas dependen del material, la posición de la tira y su patrón de LEDs.
8. Para acceder al pestillo, apaga y desenchufa el USB, retira los cuatro M3 exteriores y levanta la cubierta con cuidado de los cables OLED/EJECT. No se añade una ventanilla de desbloqueo a una posición de pestillo todavía no confirmada. No fuerces el cartucho ni uses el cable como tirador.

## Puntos de control antes de imprimir la superior

- [ ] Las dos probetas apoyan en el canto del RC2 sin forzarlo y dejan que el retenedor cierre.
- [ ] El chasis baja sobre sus cuatro agujeros; el hub y las clavijas quedan libres del puente.
- [ ] El USB sale por detrás sin tensión; la guía pasa el cartucho a mano y no pisa los tornillos del puente.
- [ ] El pestillo corre en todo su recorrido con el cartucho de prueba y no toca los cables ni la cubierta.
- [ ] En el laminador, la cubierta invertida está apoyada y no hay líneas aisladas en poste, borde frontal ni ranuras de ventilación.
