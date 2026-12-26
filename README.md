# MaryPeterBot

Proyecto de diseño y desarrollo progresivo de una plataforma de robótica agrícola, orientada a crear diferentes robots y máquinas especializadas mediante la reutilización de software, electrónica, comunicaciones y otros componentes cuando resulte conveniente.

El proyecto comienza con un objetivo práctico: desarrollar un robot cortacésped autónomo. A partir de los resultados obtenidos se valorará la posibilidad de desarrollar otras soluciones agrícolas.

## Visión del proyecto

MaryPeterBot busca desarrollar una base tecnológica que permita crear y gestionar diferentes máquinas agrícolas.

Entre las posibles aplicaciones se encuentran:

- Robots cortacésped.
- Robots de mantenimiento del huerto.
- Sistemas de cultivo y eliminación de malas hierbas.
- Máquinas de siega y mantenimiento del heno.
- Empacadoras y sistemas de recogida de pacas.
- Otras máquinas y herramientas agrícolas.

Estas aplicaciones son posibilidades de desarrollo, no compromisos de fabricación. Cada nueva línea se evaluará según su viabilidad técnica y económica.

## Principios de desarrollo

- Comenzar por objetivos concretos y verificables.
- Simular y validar antes de realizar inversiones importantes.
- Diseñar software modular y reutilizable.
- Adaptar el hardware a las necesidades de cada máquina.
- Permitir control manual y funcionamiento autónomo cuando sea viable.
- Priorizar la seguridad y la fiabilidad.
- Evaluar los resultados antes de continuar con nuevas máquinas.
- Mantener abierta la posibilidad de cambiar de dirección o detener el proyecto.
- Desarrollar de forma incremental, sin imponer una secuencia rígida de trabajo.

## Estado actual

La base inicial de documentación y metodología está preparada: documentos generales, decisiones aprobadas, reglas de trabajo y versionado. Se seguirá revisando a medida que avance el proyecto.

Los [requisitos del primer robot cortacésped](docs/cortacesped/requisitos.md) están aprobados. La siguiente fase es preparar la estrategia tecnológica y de simulación. Todavía no se ha iniciado la implementación del software del robot.

El primer objetivo práctico sigue siendo desarrollar un robot cortacésped autónomo, con capacidad de control manual y supervisión desde una aplicación móvil.

El inventario de hardware recoge el material disponible, pero no limita las decisiones de diseño. Se evaluará qué componentes pueden aprovecharse y cuáles será necesario adquirir.

El roadmap recoge las etapas previstas, pero no constituye una lista obligatoria de pasos ni impide trabajar en diferentes ámbitos simultáneamente.

## Documentación

- [Documento inicial](docs/project/initial-document.md): visión general, objetivos y principios del proyecto.
- [Roadmap](docs/project/roadmap.md): etapas generales y evolución prevista de MaryPeterBot.
- [Inventario de hardware](docs/project/hardware-inventory.md): material disponible y datos pendientes de confirmar.
- [Registro de decisiones](docs/project/decisiones.md): decisiones aprobadas y asuntos pendientes.
- [Versionado y Releases](docs/project/versionado.md): numeración y publicación de versiones (D-013).
- [Propuesta OpenSpec P1](openspec/changes/prototipo-electronico-p1/proposal.md): propuesta del primer prototipo electrónico.
- [Diseño OpenSpec P1](openspec/changes/prototipo-electronico-p1/design.md): enfoque técnico propuesto.
- [Especificación P1](openspec/changes/prototipo-electronico-p1/specs/control-electronico/spec.md): comportamiento esperado del prototipo.
- [Tareas P1](openspec/changes/prototipo-electronico-p1/tasks.md): tareas previstas para implementar y validar P1.

La propuesta OpenSpec P1 se conserva, pero su ejecución está aplazada (decisión D-008 del [registro de decisiones](docs/project/decisiones.md)).

## Metodología

La documentación y las decisiones técnicas se gestionan mediante GitHub y OpenSpec.

GitHub es la fuente de verdad del proyecto. Las propuestas, especificaciones, decisiones y cambios deberán quedar documentados para mantener un contexto común y facilitar el trabajo con diferentes herramientas y agentes de IA.

OpenSpec se utilizará para definir cambios funcionales y técnicos concretos, incluyendo sus requisitos, diseño, tareas y validaciones.

Los cambios se preparan en ramas cortas creadas desde `master` y se integran mediante pull request, que aprueba una persona, no una IA (D-012). Las reglas completas están en [AGENTS.md](AGENTS.md).

Los cambios pendientes podrán revisarse, modificarse o descartarse si evolucionan las necesidades o las decisiones del proyecto. No se considera obligatorio ejecutar todas las propuestas existentes.

## Licencia

MaryPeterBot es un proyecto de código abierto. Se puede usar, modificar y distribuir, también con fines comerciales, respetando las condiciones de la licencia de cada contenido:

| Contenido | Licencia |
|---|---|
| Software: código, scripts y configuración | [GPL-3.0-or-later](LICENSE) |
| Documentación y especificaciones (`README.md`, `AGENTS.md`, `docs/` y `openspec/`) | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| Diseños de hardware, cuando existan | [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt) |

Copyright © 2026 MaryPeterBot contributors.

El material de terceros conserva su propia licencia. Los archivos de `.agents/skills/` son de OpenSpec y están bajo licencia MIT.

## Próximo paso

Definir los requisitos del robot cortacésped: qué debe hacer, sus condiciones de trabajo y sus necesidades funcionales.

Después se estudiarán las alternativas de tecnología y simulación. Es un orden de prioridad que no impide solapar trabajos (D-007).