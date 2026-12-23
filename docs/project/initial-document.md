MaryPeterBot — Documento inicial del proyecto

Estado: Documento de visión general
Versión: 0.2 — Borrador para revisión

1. Propósito

Desarrollar progresivamente una plataforma de robótica y automatización agrícola que permita diseñar, simular, construir y gestionar diferentes máquinas y robots especializados.

El proyecto comenzará con un robot cortacésped autónomo. A partir de la experiencia obtenida, se estudiará la posibilidad de desarrollar otros robots y máquinas agrícolas, reutilizando el software, la electrónica, las comunicaciones y otros componentes cuando resulte conveniente.

La intención es avanzar de forma progresiva, validando la viabilidad técnica y económica antes de realizar inversiones importantes.

Este documento establece la visión general y los principios del proyecto. No constituye una especificación cerrada de todas las máquinas que podrían desarrollarse.

2. Visión del proyecto

MaryPeterBot aspira a convertirse en una plataforma tecnológica desde la que desarrollar y gestionar diferentes soluciones de robótica agrícola.

No se pretende fabricar una única máquina que haga todas las tareas, sino desarrollar máquinas especializadas que puedan compartir tecnologías y herramientas de software.

La plataforma deberá facilitar:

- Desarrollar diferentes robots y máquinas agrícolas.
- Reutilizar componentes y funcionalidades cuando sea técnicamente viable.
- Controlar las máquinas manualmente desde una aplicación móvil.
- Incorporar autonomía progresivamente, según las capacidades de cada máquina.
- Simular y validar soluciones antes de construirlas.
- Gestionar varias máquinas desde una misma aplicación.
- Evolucionar el software y evaluar mejoras de hardware con el paso del tiempo.

No se establece que todos los robots deban compartir el mismo chasis, motores o configuración mecánica. Cada máquina podrá tener una arquitectura física adaptada a su trabajo.

3. Objetivos generales

Los objetivos principales son:

1. Desarrollar una base de software común y modular.
2. Crear una aplicación para controlar y gestionar las máquinas.
3. Disponer de control manual y, cuando sea viable, funcionamiento autónomo.
4. Diseñar una arquitectura que permita incorporar nuevas máquinas.
5. Simular las funcionalidades antes de invertir en hardware.
6. Reutilizar electrónica, sensores, comunicaciones y componentes cuando tenga sentido.
7. Mantener la seguridad como requisito fundamental.
8. Evaluar la viabilidad técnica y económica de cada nueva línea de desarrollo.
9. Permitir que el proyecto evolucione, cambie de dirección o se detenga si los resultados no justifican continuar.

4. Principios de desarrollo

4.1. Empezar por un objetivo concreto

El primer objetivo práctico será desarrollar un robot cortacésped autónomo.

No se intentará construir desde el principio una plataforma capaz de realizar todas las tareas agrícolas.

4.2. Desarrollo progresivo y decisiones abiertas

Después del primer robot se estudiará qué desarrollo conviene abordar.

No se fija un orden obligatorio para todas las máquinas futuras. La siguiente podría ser un robot de mantenimiento del huerto, otra máquina agrícola o ninguna, si los resultados indican que no es viable continuar.

4.3. Simular antes de invertir

Siempre que sea posible, las funcionalidades se estudiarán mediante simulaciones antes de comprar o construir componentes físicos.

4.4. Modularidad y reutilización

Se intentará separar las funcionalidades comunes de las específicas de cada máquina.

La reutilización se realizará cuando aporte ventajas reales, sin forzar soluciones comunes que compliquen o encarezcan un diseño.

4.5. Seguridad desde el diseño

Cada robot deberá incorporar medidas de seguridad adecuadas a sus funciones, entorno y riesgos.

4.6. Gasto progresivo

Las inversiones se realizarán por etapas, justificando las compras mediante necesidades y pruebas concretas.

4.7. Aprender de cada desarrollo

Los resultados, problemas y mejoras de cada máquina servirán para orientar los siguientes desarrollos.

5. Plataforma tecnológica común

La plataforma podrá estar formada por diferentes subsistemas:

- Software común: gestión de estados, tareas, comunicaciones, seguridad, diagnóstico y actualizaciones.
- Aplicación de gestión: interfaz para controlar y supervisar las máquinas.
- Comunicaciones: intercambio de órdenes, estados y datos.
- Electrónica: controladores, placas, entradas y salidas.
- Sensores: detección del entorno y supervisión de las máquinas.
- Alimentación: baterías, carga y posibles sistemas de generación energética.
- Movimiento: tracción y desplazamiento adaptados a cada máquina.
- Herramientas de trabajo: cuchillas, brazos, herramientas de cultivo y otros mecanismos.
- Simulación: representación virtual de los robots y sus funcionalidades.

La arquitectura concreta se definirá progresivamente. No se presupone que todos los elementos sean idénticos entre máquinas.

6. Posibles líneas de desarrollo

Las siguientes son líneas de trabajo que podrían abordarse en el futuro. No representan un compromiso de construcción ni un calendario cerrado.

6.1. Robot cortacésped

Será el primer robot que se intentará desarrollar.

Permitirá trabajar y validar tecnologías fundamentales como:

- Control electrónico.
- Comunicaciones.
- Aplicación móvil.
- Movimiento y tracción.
- Sensores.
- Seguridad.
- Navegación.
- Autonomía.
- Gestión energética.

La experiencia obtenida servirá para valorar qué tecnologías pueden reutilizarse en otros desarrollos.

6.2. Robot de mantenimiento del huerto

Es una posible línea de desarrollo posterior al cortacésped.

Podría incorporar funcionalidades como:

- Eliminación de malas hierbas.
- Revisión y supervisión del estado de las plantas.
- Detección de posibles problemas.
- Identificación de necesidades de agua o nutrientes.
- Aplicación localizada de tratamientos, cuando sea viable.
- Recolección de determinados productos.
- Otras tareas de mantenimiento.

Su diseño dependerá de los cultivos, las herramientas necesarias y la viabilidad de automatizar cada tarea.

6.3. Otras máquinas agrícolas

También se podrán estudiar otras aplicaciones, entre ellas:

- Cultivadores y máquinas de preparación del terreno.
- Segadoras.
- Volteadoras e hileradoras.
- Empacadoras de pacas pequeñas.
- Máquinas de recogida y carga de pacas.
- Nuevas soluciones de automatización agrícola.

Estas máquinas se desarrollarán únicamente si existe una justificación técnica y económica. No se establece un orden fijo entre ellas.

6.4. Nuevas aplicaciones

La plataforma podrá ampliarse a otras tareas agrícolas que aparezcan durante el desarrollo o que se identifiquen como oportunidades viables.

7. Control manual y funcionamiento autónomo

La intención es que las máquinas puedan controlarse desde una aplicación móvil.

El control manual permitirá, según las capacidades de cada máquina:

- Iniciar y detener operaciones.
- Controlar movimientos.
- Activar herramientas.
- Consultar estados.
- Supervisar tareas.
- Recibir avisos y errores.

También se desarrollarán capacidades autónomas cuando sean técnica y económicamente viables.

El nivel de autonomía podrá ser diferente para cada máquina. No será obligatorio que todas realicen todas sus tareas de manera autónoma.

8. Aplicación de gestión

Se pretende disponer de una aplicación común para gestionar las diferentes máquinas del proyecto.

Entre sus posibles funcionalidades estarán:

- Registrar y configurar robots.
- Consultar el estado de cada máquina.
- Controlar manualmente sus funciones.
- Iniciar, detener y supervisar tareas.
- Consultar errores y avisos.
- Consultar históricos de funcionamiento.
- Gestionar actualizaciones de software.
- Supervisar varias máquinas.
- Configurar parámetros de trabajo.

La aplicación deberá adaptarse a las funciones de cada máquina sin obligar a que todas tengan los mismos controles.

9. Simulación y validación

La simulación será una parte importante del desarrollo.

El objetivo es poder probar tanto el software como el comportamiento de los robots antes de construirlos físicamente.

Según las posibilidades de las herramientas utilizadas, se podrán simular:

- Movimiento y desplazamiento.
- Sensores y detección del entorno.
- Actuadores y herramientas.
- Controladores y lógica de funcionamiento.
- Comunicaciones.
- Seguridad y situaciones de error.
- Navegación y autonomía.
- Entorno de trabajo.
- Interacción con la aplicación de gestión.

Se intentará reutilizar el software desarrollado para la simulación en los robots físicos, evitando duplicar lógica innecesariamente.

La simulación reducirá riesgos y costes, pero no sustituirá las pruebas físicas necesarias antes de utilizar una máquina en condiciones reales.

10. Evolución del software

El software será una de las partes fundamentales de la plataforma.

Se buscará mantener una base común que pueda evolucionar y recibir mejoras a medida que se desarrollen nuevas máquinas.

Las actualizaciones deberán tener en cuenta:

- Compatibilidad con el hardware.
- Compatibilidad entre versiones.
- Seguridad.
- Rendimiento.
- Fiabilidad.
- Posibilidad de recuperación ante errores.

No se aplicarán automáticamente mejoras que puedan dejar una máquina en un estado incompatible o inseguro.

11. Evolución y actualización del hardware

El hardware también podrá evolucionar.

Cuando se desarrolle una máquina nueva, sus componentes podrán aportar mejoras respecto a los utilizados anteriormente.

Por ejemplo, si una empacadora utiliza un motor más eficiente que el empleado en los primeros cortacéspedes, se podrá estudiar si merece la pena sustituir los motores de algunas unidades anteriores.

La decisión deberá valorar:

- Mejora de rendimiento.
- Reducción del consumo.
- Fiabilidad y vida útil.
- Compatibilidad mecánica y eléctrica.
- Coste del componente.
- Coste de instalación.
- Tiempo de parada.
- Disponibilidad de repuestos.
- Beneficio esperado.

El objetivo será conocer cuándo compensa actualizar una máquina y cuándo resulta más razonable mantener sus componentes originales.

12. Energía y alimentación

Cada máquina tendrá unas necesidades energéticas diferentes.

Se estudiarán soluciones como:

- Baterías.
- Sistemas de carga.
- Alimentación eléctrica.
- Integración de paneles solares cuando resulte conveniente.
- Gestión y monitorización del consumo.

No se impondrá una única solución energética para todos los robots. Se dimensionará según el trabajo, la autonomía y las condiciones de uso de cada máquina.

13. Metodología de trabajo y documentación

El desarrollo se organizará mediante fases, tareas y especificaciones.

Se utilizará OpenSpec para definir y revisar los cambios funcionales antes de implementarlos.

La documentación del repositorio será la referencia común para las decisiones del proyecto.

Se mantendrán documentados, entre otros aspectos:

- Visión general.
- Arquitectura.
- Requisitos.
- Especificaciones de cada máquina.
- Decisiones técnicas.
- Inventario de hardware.
- Simulaciones.
- Pruebas y resultados.
- Problemas conocidos.
- Cambios y evolución.

Cada desarrollo deberá tener objetivos y criterios de aceptación que permitan evaluar sus resultados.

14. Estrategia de desarrollo y viabilidad

El desarrollo de las máquinas no seguirá necesariamente una secuencia predeterminada.

La estrategia inicial será:

1. Desarrollar el cortacésped como primer objetivo práctico.
2. Validar las tecnologías y evaluar los resultados.
3. Estudiar qué otra aplicación puede aportar más valor y resultar viable.
4. Definir el siguiente desarrollo únicamente cuando existan motivos suficientes.
5. Repetir la evaluación después de cada etapa.

Antes de iniciar una nueva máquina se valorarán:

- Viabilidad técnica.
- Coste de desarrollo.
- Coste de fabricación.
- Complejidad mecánica y de software.
- Posibilidad de reutilizar tecnologías existentes.
- Beneficio esperado.
- Tiempo necesario.
- Riesgos y mantenimiento.

El proyecto podrá cambiar de dirección, aplazar desarrollos o detenerse si no se cumplen las condiciones necesarias.

No se considerará un fracaso decidir que una máquina no merece la pena construir.

15. Estado actual del proyecto

El proyecto se encuentra en sus primeras fases de preparación.

La planificación actual del primer robot se organiza así:

- P0 — Definición y preparación: organización de la documentación, repositorio, OpenSpec e inventario de hardware.
- P1 — Prototipo electrónico básico: validación del ESP32 y de la lógica mediante LEDs, sin motores ni cuchillas.
- P2 — Comunicación y control: incorporación de comunicación inalámbrica y control desde un dispositivo móvil, manteniendo las salidas simuladas.

Las fases posteriores del cortacésped incorporarán movimiento, corte, sensores, seguridad, navegación y pruebas en terreno.

El alcance técnico de P1 y P2 se mantiene como está definido en sus especificaciones actuales. La visión más amplia de MaryPeterBot no implica modificar automáticamente esos trabajos.

16. Aspectos pendientes de definición

Se concretarán a medida que avance el proyecto:

- Arquitectura definitiva del software común.
- Tecnologías de la aplicación de gestión.
- Comunicaciones entre máquinas y aplicación.
- Electrónica y controladores.
- Sistemas de navegación.
- Simulación y herramientas de desarrollo.
- Compatibilidad entre hardware y software.
- Gestión de actualizaciones.
- Sistemas energéticos.
- Grado de autonomía de cada máquina.
- Diseño mecánico específico de cada aplicación.
- Viabilidad de las futuras líneas de desarrollo.

17. Criterio general de éxito

MaryPeterBot tendrá éxito si consigue desarrollar una base tecnológica útil y reutilizable para crear y gestionar soluciones de robótica agrícola.

El primer objetivo será demostrar la viabilidad del cortacésped. A partir de sus resultados se decidirá si conviene continuar con otros robots, qué aplicaciones tienen más sentido y hasta dónde merece la pena llevar el proyecto.

La prioridad será construir soluciones que funcionen, sean seguras, puedan mantenerse y justifiquen el esfuerzo y la inversión realizados.