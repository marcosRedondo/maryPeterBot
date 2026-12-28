# MaryPeterBot — Versionado y Releases

**Estado:** Aprobado (D-013)  
**Última actualización:** 2026-12-28

## 1. Versión única

Todo el repositorio comparte una sola versión: documentación, especificaciones y, cuando exista, código.

## 2. Formato

Se usa [SemVer](https://semver.org/lang/es/) con versiones `0.x.y`, mientras el proyecto está en desarrollo inicial. Las etiquetas llevan el prefijo `v`: `v0.x.y`.

| Cambio | Cuándo | Ejemplo |
|---|---|---|
| `x` | La versión incluye un hito. `y` vuelve a 0. | `v0.1.3` → `v0.2.0` |
| `y` | Cualquier otra publicación: correcciones, ajustes, documentos o funciones que no sean un hito. | `v0.2.0` → `v0.2.1` |

Un **hito** es un resultado que la persona responsable aprueba como tal. Se registra en la tabla «Hitos aprobados» mediante un pull request; la aprobación es su fusión por esa persona.

Si desde la última Release se ha añadido algún hito a la tabla, se incrementa `x` (una sola vez). Si no, se incrementa `y`.

Mientras la versión sea `0.x.y`, cualquier incremento de `x` puede incluir cambios incompatibles con lo anterior; sus notas deben indicarlos. Los incrementos de `y` no deben introducirlos.

No todos los pull requests generan una versión. El paso a `1.0.0` requerirá una decisión expresa.

La primera versión será `v0.1.0`. Antes de publicarla, la auditoría de documentación y configuración debe estar terminada y la persona responsable debe autorizar expresamente la publicación. Superar la auditoría no autoriza publicar. El commit se verifica como indica el apartado 4.

### Hitos aprobados

| Fecha | Hito | Pull request |
|---|---|---|
| 2026-12-28 | Requisitos del primer robot cortacésped | #13 y #14 |

## 3. Quién publica

La persona responsable decide cuándo se publica una versión. Una IA solo puede crear etiquetas o Releases con autorización expresa para esa versión.

## 4. Cómo publicar una Release

1. Comprobar que los cambios están fusionados en `master`, anotar el commit que se va a etiquetar y verificar que la comprobación `documentacion` ha pasado **en ese commit**.
2. En GitHub, abrir **Releases → Draft a new release**.
3. En **Choose a tag**, escribir la nueva versión (`v0.x.y`) y crear la etiqueta.
4. En **Target**, elegir el commit anotado de `master`. Si se elige la rama `master`, verificar antes que su último commit sigue siendo ese.
5. Usar la versión como título.
6. Pulsar **Generate release notes**, revisar el texto y resumir los cambios en español.
7. Pulsar **Publish release**.

## 5. Reglas

- Las etiquetas se crean solo sobre commits de `master`.
- Una versión publicada no se mueve ni se reutiliza. Si hay un error, se corrige con una versión nueva.
- Las Releases de GitHub son el registro de cambios; no se mantiene un `CHANGELOG` aparte.
