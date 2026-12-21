# RCS v0.8.4 · cierre de mecánica y cableado

## Orden de montaje actualizado

Primero se imprime la base 02 y se comprueba físicamente el apilado con el chasis, el difusor, la cubeta y el frontal RC2. Los separadores 13 permiten mantener la cota del zócalo mientras se diseña el 03 final. Ver [guía de la base](BASE_02_MONTAJE.md). No se fijarán ni se volverán a posicionar el servo y el pestillo antes de disponer de ese montaje.

## Acceso manual al pestillo

La posición del elevador y del pestillo se ensayó en banco; el montaje sobre chasis con cartucho y puente no fija aún sus coordenadas reales. La cota de elevación de 28 mm y el esquema v0.7.7 no posicionan por sí solos un orificio en la carcasa. No se publica un STL perforado ni una tapa de tamaño supuesto.

- **Frontera fija del diseño:** frontal RC2 y unión, cubierta gris y difusor no se recortan para el desbloqueo. Reservar provisionalmente la tapa y el recorrido para el zócalo 03; no perforar la base 02 a ciegas. Ajustar el mecanismo con una pieza desmontable sobre el chasis si el montaje real lo pide. El acceso manual no está verificado.
- **Dos fallos distintos:** sin electricidad y con servo bloqueado mecánicamente. No basta con empujar el brazo de un servo inmovilizado. La herramienta o el mando de servicio debe separar primero la biela del pestillo o evitar la transmisión, y luego permitir el retroceso completo del pestillo. La tapa debe impedir accionamiento casual; una tapa enrasada y desmontable con herramienta es la primera opción.
- **Datos del montaje:** fotos en planta y perfil con escala, puente atornillado y cartucho presentado; posición de la punta en cerrado y retracción real, tipo de cabezal de la biela, acceso lateral/inferior, interferencias con torre, tornillos y serigrafía. Usar referencias del chasis, no medir desde un borde de la mesa.
- **Ensayo de aceptación:** dispositivo apagado y desconectado, cartucho de prueba, servo inmovilizado manualmente en cerrado. Abrir la tapa, desacoplar sin forzar ni arrancar el tornillo del brazo, retirar completamente el pestillo, extraer el cartucho y restablecer el enclavamiento. Verificar tapa cerrada en uso normal y ningún contacto con cables o conectores.
- **Uso de emergencia:** detener el juego y desmontar el almacenamiento de forma segura si el sistema aún responde; después desconectar la alimentación. No forzar ni extraer un cartucho mientras está escribiendo. Un desbloqueo mecánico no sustituye la expulsión segura del software.

## UGREEN CM195 y reserva debajo del puente

La cuna de canto queda como referencia de montaje: deja atrás las torres y no se da por validada físicamente. El volumen nominal del cuerpo es 130 × 11 × 35 mm en esta orientación. Si las clavijas rectas sobresalen demasiado, el ajuste se hará en la cuna o el recorrido del cable, no en la unión frontal ni en el techo.

- Bajo la cara inferior nominal del puente Z64, cada conector dispone de 25 mm para su cuerpo y otros 20 mm para la curva del cable. La comprobación CAD extruye hasta Z19 dos prismas (USB-A 21 × 11 mm y USB-C 12 × 7 mm) en X +23 y −23, Y12. Este es el espacio axial comprobable con los datos actuales. No incluye el ensanche de una curva real.
- La reserva de 20 mm **no se mide encima del CM195**. La cuna, el paso trasero y las clavijas del hub son otra comprobación.
- Presentar los cables reales enchufados al CM195 en la posición prevista. Una foto lateral con regla y la altura del punto más alto, desde el plano de apoyo del hub, permite comparar con el techo y decidir una modificación de la cuna o una clavija acodada. Mantener acceso a puertos, alivio de tracción, ventilación y desmontaje.
