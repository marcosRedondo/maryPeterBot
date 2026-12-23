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

El proyecto se encuentra en una fase de preparación tecnológica y planificación de la simulación.

El primer desarrollo previsto es un robot cortacésped autónomo. Antes y durante su desarrollo se estudiarán las tecnologías, arquitecturas y herramientas necesarias, utilizando simulaciones y prototipos para validar las distintas soluciones.

El inventario de hardware recoge el material disponible, pero no limita las decisiones de diseño. Se evaluará qué componentes pueden aprovecharse y cuáles será necesario adquirir.

El roadmap recoge las principales etapas previstas, pero no constituye una lista obligatoria de pasos ni impide trabajar en diferentes ámbitos simultáneamente.

## Documentación

- [Documento inicial](docs/project/initial-document.md): visión general, objetivos y principios del proyecto.
- [Roadmap](docs/project/roadmap.md): etapas generales y evolución prevista de MaryPeterBot.
- [Inventario de hardware](docs/project/hardware-inventory.md): material disponible y datos pendientes de confirmar.
- [Registro de decisiones](docs/project/decisiones.md): decisiones aprobadas y asuntos pendientes.
- [Propuesta OpenSpec P1](openspec/changes/prototipo-electronico-p1/proposal.md): propuesta del primer prototipo electrónico.
- [Diseño OpenSpec P1](openspec/changes/prototipo-electronico-p1/design.md): enfoque técnico propuesto.
- [Especificación P1](openspec/changes/prototipo-electronico-p1/specs/control-electronico/spec.md): comportamiento esperado del prototipo.
- [Tareas P1](openspec/changes/prototipo-electronico-p1/tasks.md): tareas previstas para implementar y validar P1.

La propuesta OpenSpec P1 se conserva, pero su ejecución está aplazada (decisión D-008 del [registro de decisiones](docs/project/decisiones.md)).

## Metodología

La documentación y las decisiones técnicas se gestionan mediante GitHub y OpenSpec.

GitHub es la fuente de verdad del proyecto. Las propuestas, especificaciones, decisiones y cambios deberán quedar documentados para mantener un contexto común y facilitar el trabajo con diferentes herramientas y agentes de IA.

OpenSpec se utilizará para definir cambios funcionales y técnicos concretos, incluyendo sus requisitos, diseño, tareas y validaciones.

Los cambios pendientes podrán revisarse, modificarse o descartarse si evolucionan las necesidades o las decisiones del proyecto. No se considera obligatorio ejecutar todas las propuestas existentes.

## Próximo paso

Estudiar las alternativas de simulación y definir una estrategia inicial que permita comparar tecnologías, validar soluciones y determinar las necesidades reales de hardware antes de realizar inversiones.