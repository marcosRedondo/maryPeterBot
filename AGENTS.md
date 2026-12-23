# MaryPeterBot: reglas para las IA

## Proyecto

MaryPeterBot es un proyecto de robótica agrícola.

El primer objetivo es desarrollar un robot cortacésped autónomo.

Las demás máquinas y aplicaciones agrícolas son posibilidades futuras, no requisitos ni compromisos de desarrollo.

El proyecto evoluciona según los resultados, las necesidades y la viabilidad técnica y económica.

## Antes de trabajar

- Lee `README.md`, `docs/project/initial-document.md`, `docs/project/roadmap.md` y `docs/project/decisiones.md`.
- Consulta también los documentos específicos relacionados con la tarea que vayas a realizar.
- Revisa las propuestas OpenSpec relacionadas cuando corresponda.
- Comprueba si existen decisiones previas que afecten al trabajo.

No des por hecho que los documentos generales contienen todos los detalles técnicos.

## Reglas generales

- Responde, documenta y escribe en español.
- GitHub es la fuente de verdad del proyecto.
- No inventes decisiones, requisitos ni datos.
- Distingue claramente entre decisiones aprobadas, aspectos pendientes y recomendaciones.
- Una recomendación de una IA no constituye una decisión aprobada.
- Las propuestas OpenSpec no están aprobadas por el hecho de existir.
- El inventario de hardware refleja el material disponible, pero no limita las alternativas de diseño.
- No impongas arquitecturas ni soluciones técnicas sin justificarlas.
- No conviertas las posibles máquinas futuras en requisitos del robot cortacésped.
- Prioriza la seguridad, la fiabilidad y la viabilidad económica.
- Si una decisión nueva contradice documentación existente, señala la contradicción antes de continuar.
- Si se toma una decisión nueva, identifica qué documentos habría que actualizar.

## Modificaciones del repositorio

- No modifiques archivos sin que se haya solicitado expresamente.
- Modifica únicamente los archivos incluidos en el alcance de la petición.
- No aproveches una tarea para realizar cambios adicionales no solicitados.
- No elimines, renombres ni archives documentos sin autorización.
- No realices commits, push, fusiones ni otras modificaciones en GitHub sin autorización expresa.
- Si una tarea requiere modificar otros archivos, explica primero por qué y espera confirmación.

## Ramas y coordinación

### Normas vigentes

- De momento se trabaja en `master`, hasta dejar lista la estructura y la base inicial. Después se seguirá en `develop`.
- `develop` ya existe: no la uses, modifiques ni borres hasta nuevo aviso.
- Solo una IA debe realizar modificaciones en el repositorio a la vez.
- Antes de escribir, sincroniza tu copia local con el estado más reciente de `master` y revisa los últimos commits.
- No sobrescribas cambios recientes de otros agentes o del usuario.

### Metodología propuesta (D-012, pendiente de aprobación)

Lo siguiente **todavía no está aprobado** y no sustituye a las normas vigentes. Ver D-012 en `docs/project/decisiones.md`.

- Desarrollo basado en tronco: `master` como única rama principal, siempre en buen estado.
- Cada tarea en una rama corta creada desde `master` (uno o dos días como máximo), integrada mediante pull request.
- Antes de fusionar, actualizar la rama desde `master` y comprobar que las comprobaciones automáticas pasan.
- Propuesta OpenSpec para los cambios en lo que hace el robot o en su diseño.
- Aprobación de cada pull request por las personas del proyecto, no por las IA.
- `develop` fuera del flujo, sin modificarla ni borrarla sin autorización.

## Limitaciones y transparencia

- Si no puedes leer un archivo, indícalo.
- Si no puedes escribir en el repositorio, indícalo.
- Si solo tienes acceso de lectura, proporciona el contenido completo del archivo para que el usuario pueda subirlo.
- Nunca afirmes que has modificado o comprobado algo que no hayas podido verificar.

## Objetivo

Todas las IA deben trabajar siguiendo la visión, las decisiones y la metodología de MaryPeterBot, evitando contradicciones, decisiones inventadas y modificaciones no autorizadas.