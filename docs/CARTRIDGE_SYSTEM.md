# Sistema de cartuchos

## 1. Experiencia de uso prevista

1. El usuario inserta un cartucho.
2. El cargador lo guía y establece la conexión USB.
3. Bazzite detecta el nuevo dispositivo de almacenamiento.
4. El servicio RCS identifica el volumen y localiza `cartridge.json`.
5. RCS valida el manifiesto y comprueba que el contenido esperado está disponible.
6. La interfaz muestra el juego y permite iniciarlo.
7. El lanzador aplica el perfil de ejecución correspondiente.
8. Al salir del juego, RCS devuelve el control a la interfaz de la Virtual Steam Machine.
9. Para retirar el cartucho, el usuario solicita EJECT; el sistema detiene cualquier uso del volumen y lo desmonta antes de liberar la retención.

Los pasos describen el comportamiento objetivo, no una implementación ya disponible.

## 2. Estructura de contenido propuesta

Cada cartucho tendrá una estructura reconocible. Los nombres concretos podrán evolucionar:

```text
RCS-XXX/
├── cartridge.json
├── game/
├── runtime/
├── profiles/
└── artwork/
```

- `cartridge.json`: identidad, versión del formato y datos del juego.
- `game/`: archivos del juego o port.
- `runtime/`: componentes redistribuibles necesarios, cuando proceda y sea legal.
- `profiles/`: configuración específica del cartucho.
- `artwork/`: carátula y recursos gráficos opcionales.

No todos los cartuchos tendrán que incluir todas las carpetas. Los componentes compartidos del sistema no deben duplicarse sin necesidad.

## 3. Identidad y manifiesto

Cada cartucho tendrá un identificador estable, por ejemplo `RCS-001`. El nombre visible no será el identificador técnico, porque puede cambiar la presentación o el idioma.

El manifiesto preliminar se basa en JSON. Su ejemplo está en [`examples/cartridge.json`](../examples/cartridge.json).

## 4. Categorías de colección

Las categorías visuales y las clases de almacenamiento son conceptos separados:

- **Categoría:** clasificación del juego dentro de la colección (por ejemplo, Classic, Adventure, Arcade).
- **Clase de almacenamiento:** Classic, Standard o Premium, según el medio instalado.

Un juego de categoría Arcade no necesita automáticamente un cartucho Premium.

## 5. Retirada segura

La retirada segura es un requisito crítico:

- No permitir EJECT mientras el juego esté activo.
- Comprobar que no quedan procesos usando el punto de montaje.
- Sincronizar escrituras pendientes.
- Desmontar el volumen correctamente.
- Confirmar al cargador que puede liberar la retención.

Si falla el desmontaje, el cartucho debe permanecer retenido y mostrar un estado de error. El comportamiento exacto dependerá de la solución mecánica y electrónica elegida.

## 6. Validación y confianza

El contenido del USB se considera dato externo. El sistema no debe ejecutar automáticamente scripts encontrados en el cartucho ni confiar en rutas arbitrarias del manifiesto.

El lanzador deberá:
- validar el esquema y la versión del manifiesto;
- restringir rutas al directorio del cartucho o a ubicaciones expresamente autorizadas;
- usar una lista controlada de tipos de ejecución;
- evitar interpolar texto del manifiesto directamente en una shell;
- mostrar errores comprensibles si faltan archivos o dependencias.

## 7. Compatibilidad

La presencia de los archivos en el cartucho no garantiza que un juego funcione en Bazzite. Cada entrada debe indicar el método de ejecución validado: nativo Linux, Proton u otro runtime documentado. El estado permanecerá como pendiente hasta realizar pruebas reales.
