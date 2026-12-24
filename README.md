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

El proyecto se encuentra en una fase de preparación y consolidación de su documentación y metodología de trabajo.

La prioridad actual es dejar coherentes y suficientemente definidos los documentos generales del proyecto, las decisiones aprobadas, el alcance del primer robot y la forma en que se organizarán los futuros trabajos.

El primer objetivo práctico sigue siendo desarrollar un robot cortacésped autónomo, con capacidad de control manual y supervisión desde una aplicación móvil.

Después, la atención pasará al estudio de las tecnologías y herramientas de simulación. Es un orden de prioridad que no impide solapar trabajos (D-007). La simulación permitirá comparar alternativas, reducir incertidumbres y determinar las necesidades reales de hardware antes de realizar inversiones importantes.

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

### Flujo de ramas y Pull Requests

- `master` es la única rama principal y debe mantenerse en buen estado.
- Cada cambio se desarrolla en una rama temporal y corta creada directamente desde `master`.
- Los cambios se proponen mediante una Pull Request hacia `master`; no se integran mediante cambios directos en la rama principal.
- Antes de la fusión deben pasar las comprobaciones automáticas exigidas por el repositorio y la rama debe estar actualizada con `master`.
- Actualmente, Marcos es la única persona autorizada para revisar, aceptar y fusionar Pull Requests. El propietario del repositorio podrá autorizar a otras personas humanas en el futuro. Las IA pueden preparar y analizar PR, pero no aprobarlas, fusionarlas ni activar la fusión automática.
- `develop` no forma parte del flujo de trabajo y no debe modificarse ni eliminarse sin autorización expresa.

Las reglas completas están en [AGENTS.md](AGENTS.md) (D-012).

Los cambios pendientes podrán revisarse, modificarse o descartarse si evolucionan las necesidades o las decisiones del proyecto. No se considera obligatorio ejecutar todas las propuestas existentes.

## Próximo paso

Completar y revisar la documentación general del proyecto, asegurando la coherencia entre la visión, los objetivos, las decisiones aprobadas, el roadmap y la metodología de trabajo.

Sin bloquear otros trabajos, el siguiente foco previsto es estudiar las alternativas de simulación y definir una estrategia inicial para validar las soluciones del robot cortacésped.