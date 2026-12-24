# MaryPeterBot: reglas para las IA

## Proyecto

MaryPeterBot es un proyecto de robótica agrícola.

El primer objetivo es desarrollar un robot cortacésped autónomo.

Las demás máquinas y aplicaciones agrícolas son posibilidades futuras, no requisitos ni compromisos de desarrollo.

El proyecto evoluciona según los resultados, las necesidades y la viabilidad técnica y económica.

## Antes de trabajar

- Lee `README.md`, `docs/project/initial-document.md`, `docs/project/roadmap.md` y `docs/project/decisiones.md`.
- Consulta también los documentos específicos relacionados con la tarea que vayas a realizar.
- Antes de crear etiquetas, preparar o publicar una Release, o modificar la política de versiones, lee `docs/project/versionado.md` y comprueba D-013 en `docs/project/decisiones.md`.
- Revisa las propuestas OpenSpec relacionadas cuando corresponda.
- Comprueba si existen decisiones previas que afecten al trabajo.

No des por hecho que los documentos generales contienen todos los detalles técnicos.

## Reglas generales

- Responde, documenta y escribe en español.
- GitHub es la fuente de verdad del proyecto.
- No inventes decisiones, requisitos ni datos.
- Distingue claramente entre decisiones aprobadas, aspectos pendientes y recomendaciones.
- Una recomendación de una IA no constituye una decisión aprobada.
- Respeta la política de versión única y Releases de `docs/project/versionado.md` (D-013).
- Ninguna IA puede crear etiquetas de versión ni crear o publicar Releases sin autorización expresa de una persona responsable del proyecto para esa versión concreta. Las etiquetas publicadas no se mueven ni se reutilizan.
- La autorización para publicar una versión no sustituye la aprobación humana de los pull requests; las personas responsables conservan la decisión final y realizan ellas mismas las fusiones.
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

Metodología aprobada: desarrollo basado en tronco (D-012 en `docs/project/decisiones.md`).

- `master` es la única rama principal y debe estar siempre en buen estado.
- Todas las ramas de trabajo se crean directamente desde `master` y duran preferiblemente uno o dos días como máximo.
- Los cambios se integran mediante pull request.
- Antes de fusionar, actualiza la rama desde `master` y comprueba que las validaciones automáticas pasan.
- Los cambios funcionales o de diseño del robot siguen OpenSpec.
- Los pull requests requieren aprobación humana, no de las IA.
- La aprobación final de un pull request corresponde a una persona responsable del proyecto y se materializa cuando esa persona lo fusiona. Actualmente, Marcos es la única persona autorizada para ejercer esta responsabilidad. El propietario del repositorio podrá autorizar a otras personas humanas en el futuro. No se exige una segunda persona ni una revisión formal en GitHub.
- Persona responsable es una persona humana a la que el propietario del repositorio ha autorizado para aprobar y fusionar. Una IA nunca lo es.
- Las IA pueden analizar, recomendar y preparar pull requests, pero no aprobarlos, fusionarlos ni activar la fusión automática, aunque tengan acceso con su cuenta.
- Las IA no deben presentar un pull request como aprobado antes de que una persona responsable lo haya fusionado.
- `develop` queda fuera del flujo: no la modifiques ni la elimines sin autorización expresa.
- Solo una IA debe realizar modificaciones en el repositorio a la vez.
- Antes de escribir, sincroniza tu copia local con el estado más reciente de `master` y revisa los últimos commits.
- No sobrescribas cambios recientes de otros agentes o del usuario.

## Limitaciones y transparencia

- Si no puedes leer un archivo, indícalo.
- Si no puedes escribir en el repositorio, indícalo.
- Si solo tienes acceso de lectura, proporciona el contenido completo del archivo para que el usuario pueda subirlo.
- Nunca afirmes que has modificado o comprobado algo que no hayas podido verificar.

## Objetivo

Todas las IA deben trabajar siguiendo la visión, las decisiones y la metodología de MaryPeterBot, evitando contradicciones, decisiones inventadas y modificaciones no autorizadas.