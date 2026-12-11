# Retro Cartridge System (RCS)

**Un sistema físico y modular de cartuchos para lanzar juegos de PC en Bazzite/Linux.**

<p align="center">
  <img src="assets/concept/rcs-concept-v0.1.jpg"
       alt="Diseño conceptual del Retro Cartridge System: cargador retrofuturista y cartuchos intercambiables"
       width="900">
</p>

RCS es un proyecto experimental que busca recuperar la experiencia de insertar un cartucho en una consola clásica, combinándola con almacenamiento USB, carcasas coleccionables y un lanzador de juegos integrado con **Virtual Steam Machine**.

> **Estado del proyecto:** hardware v0.7 en desarrollo; cartucho Kingston v0.4 validado físicamente; base definitiva pendiente. El software tiene su propia numeración y validaciones.

## Objetivos

- Insertar un cartucho físico para identificar y seleccionar un juego.
- Almacenar en cada cartucho los archivos del juego/port y sus metadatos.
- Detectar el dispositivo de forma segura en Bazzite/Linux.
- Validar un manifiesto `cartridge.json` antes de iniciar nada.
- Aplicar un perfil de ejecución específico para cada juego.
- Lanzar el juego y permitir volver al menú de la Virtual Steam Machine.
- Crear cartuchos coleccionables con un formato exterior común.

## Concepto

El cartucho contiene una unidad USB. El cargador es un periférico mecánico de conexión, guiado y expulsión: **no necesita un ordenador independiente**. El PC ejecuta el software RCS y detecta la unidad conectada.

## Catálogo inicial

| ID provisional | Juego | Plataforma / versión de referencia |
|---|---|---|
| RCS-001 | Pokopia | Port preparado por el usuario; detalles técnicos pendientes |
| RCS-002 | Disney's Aladdin (1993) | Super Nintendo (SNES) |
| RCS-003 | Kirby 64 | Nintendo 64 |
| RCS-004 | Kirby and the Forgotten Land | Port preparado por el usuario; detalles técnicos pendientes |

La inclusión en el catálogo no implica que los archivos sean nativos de Linux ni que se haya validado su ejecución en Bazzite. Cada paquete deberá probarse individualmente.

## Documentación

- [Estado del proyecto](docs/PROJECT_STATUS.md)
- [Especificación de diseño](docs/DESIGN_SPECIFICATION.md)
- [Hardware](docs/HARDWARE.md)
- [Sistema de cartuchos](docs/CARTRIDGE_SYSTEM.md)
- [Arquitectura de software](docs/SOFTWARE_ARCHITECTURE.md)
- [Catálogo de juegos](docs/GAME_CATALOG.md)
- [Hoja de ruta](docs/ROADMAP.md)
- [Manifiesto de ejemplo](examples/cartridge.json)

## Principios de diseño

1. **Bazzite/Linux como plataforma objetivo.** No se plantea Windows como sistema operativo del proyecto.
2. **Formato exterior común.** Los cartuchos comparten carcasa y sistema de inserción; el soporte interior puede variar.
3. **Pendrive Kingston para el prototipo actual; SSD como evolución prevista.** Priorizar coste y fiabilidad.
4. **Seguridad antes de expulsar.** No retirar una unidad mientras el juego o el sistema estén escribiendo en ella.
5. **Compatibilidad verificada, no supuesta.** Cada juego tendrá un perfil y un estado de pruebas documentados.

## Estado de esta entrega

La revisión documental v0.2 incorpora el registro de decisiones y la referencia estética maestra, sin validar aún dimensiones ni hardware. Los cambios se presentan mediante pull request para aprobación del usuario. No simplificar la estética original.

RCS v0.1 establece la visión, los bloques funcionales, el catálogo inicial y el formato preliminar del manifiesto. Incluye ahora un prototipo de firmware y simulador Python, sin electrónica definitiva, CAD validado ni lanzador ejecutable. Véase [Software v0.1](software/README.md).

## Idioma

La documentación de desarrollo se mantiene principalmente en español. Los nombres de archivos, identificadores y campos de configuración se mantienen en inglés para facilitar la interoperabilidad.

## Licencias

RCS utiliza licencias distintas según el tipo de material:

- **Software:** [MIT License](LICENSE).
- **Hardware y diseños 3D:** [CERN-OHL-S-2.0](LICENSE-HARDWARE).
- **Documentación:** [CC BY 4.0](LICENSE-DOCUMENTATION).
- **Imágenes y recursos gráficos:** consulta [LICENSE-MEDIA](LICENSE-MEDIA.md).

La fabricación y venta comercial de productos basados en los diseños de
hardware está permitida. Si distribuyes diseños modificados o productos
cubiertos por CERN-OHL-S-2.0, debes cumplir sus obligaciones de reciprocidad
y poner a disposición el código fuente completo correspondiente bajo la misma
licencia, conforme a sus términos.

Las licencias anteriores solo cubren el material original de RCS que
corresponda a cada categoría. No conceden derechos sobre juegos, carátulas,
personajes, logotipos, marcas ni otros contenidos de terceros. Consulta
[LICENSE-MEDIA](LICENSE-MEDIA.md) antes de reutilizar recursos visuales.

## Software v0.2 experimental

Ocho IDs sincronizados con las fichas de Guides. Nuevo esquema 2, perfiles locales y comprobación estructural; lanzamiento manual explícito de cuatro ports nativos. Los otros cuatro permanecen bloqueados por requisitos pendientes. Las partidas se documentan sin migración ni redirección. No se modifica CAD ni firmware. Véase [guía v0.2](software/V02.md). Pruebas reales pendientes.

## Hardware v0.7 — 2026-12-11
Base aprobada de 180 × 126 × 76 mm; cartucho de 104 × 85 × 16 mm. Pokopia probado satisfactoriamente desde Kingston 64 GB. Interfaz dual USB-A/USB-C en desarrollo. Véase [registro de cambios hardware](docs/CHANGELOG.md). No es una liberación de fabricación.

## Cartucho Kingston v1.0 — validado 2026-12-11
El usuario imprimió y probó RC2 satisfactoriamente. Geometría congelada: 104 × 85 × 16 mm, soporte integrado, sin retenedor independiente. Base v0.7 aún experimental.
