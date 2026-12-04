# Catálogo inicial de juegos

Este catálogo recoge los cuatro juegos que el usuario ha indicado que tiene preparados para el proyecto. Los datos técnicos de cada port deberán verificarse antes de crear cartuchos definitivos.

| ID | Juego | Plataforma / referencia | Estado RCS |
|---|---|---|---|
| RCS-001 | Pokopia | Port preparado por el usuario; plataforma y runtime exactos pendientes de documentar | Preparado por el usuario; validación RCS pendiente |
| RCS-002 | Disney's Aladdin (1993) | Super Nintendo (SNES) | Preparado por el usuario; validación RCS pendiente |
| RCS-003 | Kirby 64 | Nintendo 64 | Preparado por el usuario; validación RCS pendiente |
| RCS-004 | Kirby and the Forgotten Land | Port preparado por el usuario; plataforma y runtime exactos pendientes de documentar | Preparado por el usuario; validación RCS pendiente |

## Datos pendientes por juego

Antes de aprobar un cartucho se debe registrar:

- procedencia y formato de los archivos;
- tamaño real de la instalación;
- sistema operativo/runtime requerido;
- compatibilidad comprobada con Bazzite;
- uso o no de Proton;
- dependencias adicionales;
- método de lanzamiento;
- mando y configuración de controles;
- resolución y ajustes gráficos recomendados;
- tiempo de carga y rendimiento;
- comportamiento al cerrar el juego;
- espacio libre recomendado.

## Estados normalizados

- **Preparado por el usuario:** el usuario dispone de los archivos o port; RCS aún no lo ha probado.
- **Pendiente de integración:** falta adaptar el contenido al formato de cartucho.
- **En pruebas:** existe un cartucho de ensayo y se está validando.
- **Validado:** inserción, identificación, lanzamiento, juego y retorno al menú comprobados en el equipo objetivo.
- **No compatible:** se ha probado y existe un impedimento documentado.

No se asignan tamaños ni compatibilidad Linux/Proton sin inspeccionar y probar los paquetes reales.

## Guías oficiales del proyecto para preparar ports PC

Referencia documental proporcionada por el usuario: [Retro-Cartridge-Guides](https://github.com/PepVentura/Retro-Cartridge-Guides), revisada el 2026-12-04. **Los juegos se usan como ports/recompilaciones para PC; no se plantean emuladores para estas entradas.** La plataforma original es únicamente metadato histórico.

| Cartucho | Proyecto documentado | Ejecución en Bazzite | Datos requeridos y preparación |
|---|---|---|---|
| RCS-002 Aladdin | [aladdinsvhc / NativeSHVC](https://github.com/PepVentura/Retro-Cartridge-Guides/blob/main/docs/aladdin-remastered-bazzite.md) | Binario nativo `aladdin` | `cart.dat` junto al binario; compilación nativa descrita en guía |
| RCS-003 Kirby 64 | [Kirby64Recomp](https://github.com/PepVentura/Retro-Cartridge-Guides/blob/main/docs/kirby64-recompiled-bazzite.md) | Binario nativo `Kirby64Recompiled` | `NK4E.z64` junto al ejecutable; recompilación estática |
| RCS-004 Kirby Forgotten Land | [Inhale](https://github.com/PepVentura/Retro-Cartridge-Guides/blob/main/docs/inhale-kirby-forgotten-land-bazzite.md) | AppImage Linux con Vulkan | Preparación previa desde `.nup` o `exefs/` y `aoc/`; los datos resultantes pueden residir en `~/Games/Inhale`, por lo que la portabilidad desde cartucho requiere estudio |

Para RCS-001 Pokopia no hay guía en este repositorio al momento de la revisión. Tampoco consta prueba de ejecución real de ninguno de estos tres ports sobre el UM790 desde Game Modules. No distribuir ROMs, datos comerciales ni claves.
