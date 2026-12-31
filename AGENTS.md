# MaryPeterBot: reglas para las IA

## Proyecto

MaryPeterBot es un proyecto de robótica agrícola.

El primer objetivo es desarrollar un robot cortacésped autónomo.

Las demás máquinas y aplicaciones agrícolas son posibilidades futuras, no requisitos ni compromisos de desarrollo.

El proyecto evoluciona según los resultados, las necesidades y la viabilidad técnica y económica.

## Antes de trabajar

- Lee `README.md`, `docs/project/initial-document.md`, `docs/project/roadmap.md` y `docs/project/decisiones.md`.
- Consulta también los documentos específicos relacionados con la tarea que vayas a realizar.
- Si la tarea afecta al robot cortacésped, lee `docs/cortacesped/requisitos.md`.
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
- Las IA no crean etiquetas ni publican Releases sin autorización expresa de la persona responsable para esa versión concreta (reglas en `docs/project/versionado.md`).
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
- Los cambios funcionales o de diseño del robot siguen OpenSpec. Qué cuenta como cambio funcional y dónde se documenta: D-016.
- La aprobación de un pull request es su fusión por la persona responsable: una persona humana, que es el propietario del repositorio o quien este autorice. No se exige una segunda persona ni una revisión formal en GitHub.
- Las IA pueden analizar, recomendar y preparar pull requests, pero no aprobarlos, fusionarlos ni activar la fusión automática, aunque tengan acceso con su cuenta, ni presentarlos como aprobados antes de su fusión.
- `develop` queda fuera del flujo: no la modifiques ni la elimines sin autorización expresa.
- Puede haber varias IA trabajando a la vez, pero en ramas distintas y cada una en su propia copia local (D-019).
- En una misma rama pueden trabajar varias IA por turnos, nunca a la vez: por ejemplo, una especifica y, cuando termina, otra implementa.
- Dos ramas abiertas no deben cambiar los mismos archivos; si es inevitable, la segunda espera.
- Antes de escribir, sincroniza tu copia local con el estado más reciente de `master` y revisa los últimos commits.
- No sobrescribas cambios recientes de otros agentes o del usuario.

## Guía de trabajo con OpenSpec

A `master` solo llegan cambios terminados y archivados (D-018). Para cada cambio funcional o de diseño del robot (D-016):

1. Crear una rama corta desde `master`.
2. Escribir el cambio OpenSpec (propuesta, diseño, especificación y tareas) y abrir el pull request en borrador.
3. La persona responsable revisa y aprueba la propuesta antes de programar.
4. Programar y probar en la misma rama, marcando las tareas.
5. Revisar el resultado contra la especificación.
6. La persona responsable lo prueba (por ejemplo, en la simulación).
7. Archivar el cambio en la rama.
8. La persona responsable fusiona el pull request.

- Un cambio, una rama y un pull request.
- Los cambios deben ser pequeños. Si no caben en una rama de uno o dos días, se dividen.
- Si el plan cambia durante la programación, primero se corrige el cambio OpenSpec.
- Las erratas y correcciones que no cambian lo esperado van en un pull request sin OpenSpec.
- Excepción: `prototipo-electronico-p1` permanece abierto en `master` mientras siga aplazado (D-008).

## Limitaciones y transparencia

- Si no puedes leer un archivo, indícalo.
- Si no puedes escribir en el repositorio, indícalo.
- Si solo tienes acceso de lectura, proporciona el contenido completo del archivo para que el usuario pueda subirlo.
- Nunca afirmes que has modificado o comprobado algo que no hayas podido verificar.

## Objetivo

Todas las IA deben trabajar siguiendo la visión, las decisiones y la metodología de MaryPeterBot, evitando contradicciones, decisiones inventadas y modificaciones no autorizadas.