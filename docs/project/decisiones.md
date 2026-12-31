# MaryPeterBot — Registro de decisiones

**Estado:** Documento activo  
**Versión:** 1.9  
**Última actualización:** 2026-12-30

## 1. Propósito

Este documento recoge las decisiones aprobadas para el proyecto MaryPeterBot y los motivos que las justifican.

Su objetivo es mantener un registro común y fiable para evitar que las decisiones se pierdan, se interpreten de forma diferente o se confundan con propuestas y recomendaciones de las herramientas de IA.

Este documento complementa el README, el documento inicial, el roadmap y las especificaciones técnicas. No pretende sustituirlos ni repetir su contenido completo.

## 2. Criterios del registro

- Solo se incorporarán decisiones que hayan sido aprobadas expresamente.
- Una propuesta de una IA no constituye una decisión aprobada.
- La existencia de un documento o una propuesta OpenSpec no implica su aprobación.
- Las alternativas que todavía se estén estudiando se identificarán como pendientes, no como decisiones.
- Cada decisión tendrá un identificador único.
- Se indicará la fecha de aprobación cuando se conozca. Si no se conoce, se indicará expresamente.
- Cuando una decisión cambie, se conservará su registro y se indicará si ha sido sustituida o descartada.
- Las decisiones deberán mantenerse coherentes con el resto de la documentación.

## 3. Decisiones aprobadas

### D-001 — Primer objetivo práctico: robot cortacésped

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

El primer objetivo práctico de MaryPeterBot será desarrollar un robot cortacésped autónomo.

**Motivo:**

Comenzar con una máquina concreta permite abordar el desarrollo de forma progresiva, validar tecnologías y obtener experiencia antes de decidir si conviene desarrollar otras soluciones agrícolas.

**Documentos relacionados:**

- `README.md`
- `docs/project/initial-document.md`
- `docs/project/roadmap.md`

### D-002 — Las máquinas futuras no son compromisos de desarrollo

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

Las demás máquinas y aplicaciones agrícolas contempladas en el proyecto son posibilidades futuras, no compromisos de fabricación ni requisitos del primer robot.

Después del cortacésped se valorará qué desarrollo resulta más conveniente, si procede realizar alguno.

**Motivo:**

Evitar que las ideas de futuras máquinas condicionen prematuramente el diseño del primer robot o conviertan el proyecto en una lista obligatoria de desarrollos.

**Documentos relacionados:**

- `README.md`
- `docs/project/initial-document.md`
- `docs/project/roadmap.md`

### D-003 — No imponer una única arquitectura mecánica a todas las máquinas

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

No se establece como requisito que todas las máquinas compartan chasis, motores, configuración mecánica o una única plataforma física.

Se buscará reutilizar software, electrónica, comunicaciones, sensores y otros componentes cuando resulte técnicamente conveniente y aporte ventajas reales.

Cada máquina tendrá sus propios requisitos y diseño.

**Motivo:**

Permitir que cada solución se adapte al trabajo que debe realizar, evitando forzar una arquitectura común cuando no resulte adecuada.

**Documentos relacionados:**

- `docs/project/initial-document.md`
- `docs/project/roadmap.md`

### D-004 — El inventario disponible no limita el diseño

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

El inventario de hardware refleja los componentes disponibles, pero no limita las alternativas de diseño.

Se estudiará qué elementos pueden aprovecharse y qué componentes adicionales sería necesario adquirir.

**Motivo:**

Evitar que las decisiones técnicas se condicionen únicamente por el material disponible antes de conocer las necesidades reales del robot.

**Documentos relacionados:**

- `README.md`
- `docs/project/initial-document.md`
- `docs/project/hardware-inventory.md`
- `docs/project/roadmap.md`

### D-005 — Utilizar simulación para comparar y validar soluciones

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

Se utilizará la simulación siempre que resulte útil para estudiar alternativas, comprobar comportamientos, detectar problemas y determinar necesidades de hardware antes de realizar inversiones.

La simulación no sustituirá completamente las pruebas físicas.

Tampoco será obligatorio completar todas las simulaciones o definir toda la arquitectura antes de comenzar a construir o probar un prototipo.

**Motivo:**

Reducir incertidumbres, evitar compras innecesarias y tomar decisiones técnicas con más información, manteniendo flexibilidad para avanzar progresivamente.

**Documentos relacionados:**

- `README.md`
- `docs/project/initial-document.md`
- `docs/project/roadmap.md`

### D-006 — Desarrollo progresivo y evaluación de viabilidad

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

El proyecto evolucionará progresivamente. Las soluciones y las nuevas líneas de desarrollo se evaluarán según su utilidad y viabilidad técnica y económica.

MaryPeterBot podrá cambiar de dirección, aplazar desarrollos, modificar soluciones o detener el proyecto si los resultados indican que no compensa continuar.

No se considera obligatorio construir todas las máquinas contempladas en la visión general.

**Motivo:**

Evitar inversiones y desarrollos que no aporten suficiente valor o que no resulten viables.

**Documentos relacionados:**

- `README.md`
- `docs/project/initial-document.md`
- `docs/project/roadmap.md`

### D-007 — Roadmap flexible y evolutivo

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

El roadmap representa una orientación general del desarrollo, no una secuencia rígida de tareas ni un calendario cerrado.

Sus etapas podrán solaparse, cambiar de orden, modificarse, ampliarse o descartarse según las necesidades y los resultados obtenidos.

**Motivo:**

Mantener una planificación útil sin impedir cambios de prioridades ni obligar a completar etapas que hayan dejado de tener sentido.

**Documentos relacionados:**

- `docs/project/initial-document.md`
- `docs/project/roadmap.md`
- `README.md`

### D-008 — Conservar OpenSpec P1, pero aplazar su ejecución

**Estado:** Aprobada  
**Fecha de aprobación:** 2026-12-23

**Decisión:**

Se conserva la propuesta OpenSpec P1 del prototipo electrónico basado en ESP32, LEDs y monitor serie, pero se aplaza su ejecución.

No se iniciarán sus tareas de montaje, programación o validación hasta que los requisitos del cortacésped y el estudio de simulación permitan determinar si el prototipo sigue siendo necesario y adecuado.

Cuando llegue ese momento, se revisará la propuesta y se decidirá si se mantiene, se adapta o se sustituye.

El aplazamiento no supone aprobar automáticamente el diseño técnico de P1 ni descartar definitivamente el prototipo.

**Motivo:**

La prioridad actual es definir correctamente las necesidades del cortacésped y estudiar las alternativas de simulación y tecnología. Ejecutar ahora P1 podría suponer invertir tiempo en validar una solución que quizá deba cambiar cuando se conozcan mejor los requisitos.

**Documentos relacionados:**

- `README.md`
- `docs/project/initial-document.md`
- `docs/project/roadmap.md`
- `openspec/changes/prototipo-electronico-p1/proposal.md`
- `openspec/changes/prototipo-electronico-p1/design.md`
- `openspec/changes/prototipo-electronico-p1/tasks.md`
- `openspec/changes/prototipo-electronico-p1/specs/control-electronico/spec.md`

### D-009 — GitHub como fuente de verdad y documentación común

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

GitHub será la fuente de verdad de MaryPeterBot. Las decisiones, especificaciones y documentación del proyecto deberán mantenerse en el repositorio para disponer de una referencia común y coherente.

**Motivo:**

Facilitar la continuidad del proyecto y permitir que las diferentes herramientas y agentes de IA trabajen sobre la misma información, evitando interpretaciones contradictorias.

**Documentos relacionados:**

- `AGENTS.md`
- `README.md`
- `docs/project/initial-document.md`

### D-010 — Seguridad desde el diseño

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

La seguridad se tendrá en cuenta desde las primeras fases de diseño, tanto en el hardware como en el software y en el funcionamiento autónomo de las máquinas.

**Motivo:**

Identificar y abordar los riesgos desde el principio, evitando que la seguridad se trate como un aspecto añadido al final del desarrollo.

**Documentos relacionados:**

- `docs/project/initial-document.md`
- `AGENTS.md`

### D-011 — Control manual y funcionamiento autónomo

**Estado:** Aprobada  
**Fecha de aprobación:** No determinada (ratificada el 2026-12-28)

**Decisión:**

El primer cortacésped deberá contemplar dos modalidades de funcionamiento:

- **Funcionamiento autónomo:** el robot podrá realizar las tareas de mantenimiento de superficies de césped de forma autónoma.
- **Control manual:** el usuario podrá manejar el robot desde una aplicación móvil cuando lo necesite.

La aplicación móvil también permitirá supervisar el robot.

Las capacidades concretas y las tecnologías necesarias para implementar estas modalidades se definirán durante el desarrollo de sus requisitos.

**Motivo:**

Permitir que el robot pueda realizar tareas de forma autónoma sin perder la posibilidad de supervisión y control por parte del usuario.

**Documentos relacionados:**

- `docs/project/initial-document.md`
- `README.md`

### D-012 — Desarrollo basado en tronco con integración continua

**Estado:** Aprobada  
**Fecha de aprobación:** 2026-12-23

**Decisión:**

`master` es la única rama principal. Los cambios se realizan en ramas cortas y se integran mediante pull request, con comprobaciones automáticas. No se utiliza GitFlow ni una rama `develop` permanente.

- Las ramas de trabajo se crean directamente desde `master`.
- Duran preferiblemente uno o dos días como máximo.
- Antes de fusionar se actualiza la rama desde `master` y se comprueba que las validaciones automáticas pasan.
- Los cambios funcionales o de diseño del robot siguen OpenSpec.
- Los pull requests requieren aprobación humana, no de las IA.
- `develop` queda fuera del flujo y no se modifica ni elimina sin autorización.

**Motivo:**

Integrar con frecuencia cambios pequeños y evitar que dos ramas permanentes se separen.

**Documentos relacionados:**

- `AGENTS.md`
- `.github/workflows/comprobaciones.yml`

### D-013 — Versión única y Releases comunes

**Estado:** Aprobada  
**Fecha de aprobación:** 2026-12-24

**Decisión:**

Todo el repositorio comparte una única versión, con SemVer `0.x.y`, etiquetas `v0.x.y` sobre `master` y Releases comunes en GitHub. La persona responsable decide cuándo se publica.

**Motivo:**

Identificar de forma inequívoca el estado conjunto de la documentación, las especificaciones y el futuro código.

**Documentos relacionados:**

- `docs/project/versionado.md`

### D-014 — Licencias de código abierto

**Estado:** Aprobada  
**Fecha de aprobación:** 2026-12-24

**Decisión:**

MaryPeterBot es de código abierto. El software se publica con GPL-3.0-or-later, la documentación y las especificaciones con CC BY-SA 4.0 y los diseños de hardware con CERN-OHL-S-2.0. El material de terceros conserva su licencia.

**Motivo:**

Permitir que cualquiera use y mejore el proyecto, obligando a compartir con la misma licencia las versiones que distribuya.

**Documentos relacionados:**

- `README.md`
- `LICENSE`
- `LICENSES/`

### D-015 — Software modular y reutilizable

**Estado:** Aprobada  
**Fecha de aprobación:** 2026-12-28

**Decisión:**

El software se desarrollará progresivamente, implementando únicamente las funcionalidades necesarias para los robots que se estén desarrollando.

- Las funcionalidades se organizarán en módulos reutilizables, evitando dependencias innecesarias respecto a un robot concreto.
- La lógica funcional se separará de las implementaciones específicas del hardware mediante interfaces cuando resulte conveniente.
- Cada robot dispondrá de su propia configuración e implementaciones de hardware.
- La arquitectura permitirá utilizar componentes simulados para desarrollar y validar el software sin necesitar siempre el hardware físico.
- La reutilización entre robots se realizará cuando aporte ventajas reales, sin imponer una arquitectura universal ni anticipar desarrollos futuros.

**Motivo:**

Poder probar el código en simulación, cambiar el hardware sin rehacer la lógica y reutilizar funcionalidades en otros robots.

**Documentos relacionados:**

- `docs/project/initial-document.md`
- `docs/cortacesped/requisitos.md`

### D-016 — Qué se documenta en cada sitio

**Estado:** Aprobada  
**Fecha de aprobación:** 2026-12-28

**Decisión:**

- `docs/cortacesped/requisitos.md` recoge qué se quiere del robot.
- Los cambios funcionales o de diseño del robot se proponen en `openspec/changes/`. Son cambios funcionales los que modifican lo que se espera que haga el robot, sus capacidades, restricciones o comportamiento, también cuando se reflejan en los requisitos.
- Las correcciones documentales que no cambian lo esperado (erratas, redacción o información que faltaba) solo necesitan un pull request.
- `openspec/specs/` contiene las especificaciones vigentes del sistema. Al completar y archivar un cambio, sus especificaciones se incorporan a ellas.

Concreta la regla de D-012 sobre el uso de OpenSpec, sin cambiarla.

**Motivo:**

Que cada dato esté en un solo sitio y evitar cambios repetidos en la documentación.

**Documentos relacionados:**

- `AGENTS.md`
- `docs/cortacesped/requisitos.md`

### D-017 — Webots y Python para la simulación

**Estado:** Aprobada  
**Fecha de aprobación:** 2026-12-29

**Decisión:**

- La simulación del robot se hará en Webots.
- Las herramientas de simulación y los controladores simulados se escribirán en Python.

No decide el lenguaje del software que se ejecute en el robot real ni el resto de la estrategia de simulación.

**Motivo:**

Webots es de código abierto, permite simular en 3D terreno, motores y sensores, y admite controladores en Python.

**Documentos relacionados:**

- `openspec/changes/simulacion-mapa-terreno/proposal.md`

### D-018 — A master solo llegan cambios terminados

**Estado:** Aprobada  
**Fecha de aprobación:** 2026-12-29

**Decisión:**

Los cambios OpenSpec se proponen, implementan, validan y archivan en su rama, y llegan a `master` ya archivados, en un único pull request. La propuesta se aprueba antes de programar. Los pasos están en `AGENTS.md`.

`prototipo-electronico-p1` es una excepción: permanece abierto en `master` mientras siga aplazado (D-008).

Concreta D-012 y D-016.

**Motivo:**

Seguir una forma de trabajo estable y que `master` no contenga cambios a medias.

**Documentos relacionados:**

- `AGENTS.md`

### D-019 — Trabajo de varias IA por ramas

**Estado:** Aprobada  
**Fecha de aprobación:** 2026-12-30

**Decisión:**

- Puede haber varias IA trabajando a la vez, pero en ramas distintas y cada una en su propia copia local.
- En una misma rama pueden trabajar varias IA por turnos, nunca a la vez: por ejemplo, una especifica y, cuando termina, otra implementa.
- Dos ramas abiertas no deben cambiar los mismos archivos; si es inevitable, la segunda espera.
- Antes de fusionar, cada rama se actualiza desde `master`, como establece D-012.

**Motivo:**

Poder avanzar en paralelo, por ejemplo especificando un cambio mientras se implementa otro, sin que los cambios se pisen.

**Documentos relacionados:**

- `AGENTS.md`

## 4. Decisiones pendientes

Este apartado recoge asuntos que todavía no constituyen decisiones aprobadas. Se irá actualizando a medida que se resuelvan.

Entre ellos:

- Medidas reales del terreno: superficie que se corta y pendiente de la rampa.
- Arquitectura mecánica y sistema de desplazamiento.
- Sistema de corte.
- Sensores y navegación.
- Arquitectura electrónica.
- Sistemas de alimentación y autonomía.
- Herramientas y estrategia de simulación.
- Arquitectura del software y comunicaciones.
- Necesidades y características del prototipo electrónico P1 cuando se vuelva a evaluar.

La lista no es exhaustiva y no implica que todos estos aspectos deban decidirse simultáneamente.

## 5. Historial de cambios del documento

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0 | 2026-12-23 | Creación del registro inicial de decisiones aprobadas. |
| 1.1 | 2026-12-23 | Se añade D-012: desarrollo basado en tronco. |
| 1.2 | 2026-12-24 | Se añade D-013: versión única y Releases comunes. |
| 1.3 | 2026-12-24 | Se unifica la redacción: estado «Aprobada» y «persona responsable». No cambia ninguna decisión. |
| 1.4 | 2026-12-24 | Se añade D-014: licencias de código abierto. |
| 1.5 | 2026-12-28 | Se añade D-015: software modular y reutilizable. |
| 1.6 | 2026-12-28 | Se añade D-016: qué se documenta en cada sitio. Se actualizan los asuntos pendientes. |
| 1.7 | 2026-12-28 | Se ratifican D-001 a D-007 y D-009 a D-011, aprobadas sin fecha conocida. No cambia su contenido. |
| 1.8 | 2026-12-30 | Se añade D-019: trabajo de varias IA por ramas. |
| 1.9 | 2026-12-30 | Se incorporan D-017 (Webots y Python para la simulación) y D-018 (a `master` solo llegan cambios terminados), aprobadas el 2026-12-29. |
