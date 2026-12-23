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

## Estado actual

El proyecto se encuentra en **P0 — Definición y preparación**.

El primer desarrollo previsto es un robot cortacésped. Su evolución inicial está organizada en las siguientes fases:

- P0: Definición y preparación.
- P1: Prototipo electrónico básico.
- P2: Comunicación inalámbrica y control desde aplicación.
- P3: Desarrollo del movimiento.
- P4: Sistema de corte.
- P5: Sensores y seguridad.
- P6: Navegación autónoma.
- P7: Pruebas en terreno.
- P8: Optimización.
- P9: Versión definitiva.

La propuesta OpenSpec `prototipo-electronico-p1` define el primer prototipo electrónico con ESP32 y salidas simuladas mediante LEDs. El inventario de hardware continúa siendo provisional y debe confirmarse antes de definir el circuito y los pines.

Estas fases corresponden al primer robot y no establecen un orden obligatorio para los posibles desarrollos posteriores.

## Documentación

- [Documento inicial](docs/project/initial-document.md): visión general, objetivos y principios del proyecto.
- [Roadmap](docs/project/roadmap.md): fases y evolución prevista del primer robot cortacésped.
- [Inventario de hardware](docs/project/hardware-inventory.md): material disponible y datos pendientes de confirmar.
- [Propuesta OpenSpec P1](openspec/changes/prototipo-electronico-p1/proposal.md): objetivo y alcance del primer prototipo.
- [Diseño OpenSpec P1](openspec/changes/prototipo-electronico-p1/design.md): enfoque técnico propuesto.
- [Especificación P1](openspec/changes/prototipo-electronico-p1/specs/control-electronico/spec.md): comportamiento esperado.
- [Tareas P1](openspec/changes/prototipo-electronico-p1/tasks.md): trabajo previsto para implementar y validar P1.

## Metodología

La documentación y las decisiones técnicas se gestionan mediante GitHub y OpenSpec.

GitHub es la fuente de verdad del proyecto. Las propuestas, especificaciones, decisiones y cambios deberán quedar documentados para mantener un contexto común y facilitar el trabajo con diferentes herramientas y agentes de desarrollo.

## Próximo paso

Confirmar el inventario físico de hardware y actualizar su documento antes de definir el circuito de prueba de P1.