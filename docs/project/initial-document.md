# MaryPeterBot — Documento inicial del proyecto

**Estado:** Documento de visión general  
**Versión:** 0.3 — Borrador para revisión

## 1. Propósito

MaryPeterBot es un proyecto orientado al diseño y desarrollo progresivo de una plataforma de robótica agrícola, con capacidad para crear diferentes máquinas y robots especializados.

El proyecto comienza con un objetivo práctico y concreto: desarrollar un robot cortacésped autónomo. A partir de esa experiencia se evaluará la posibilidad de desarrollar otras máquinas y soluciones agrícolas.

## 2. Visión del proyecto

La visión a largo plazo es disponer de una plataforma tecnológica común que permita desarrollar diferentes robots y máquinas agrícolas, reutilizando software, electrónica, comunicaciones, sensores y otros componentes cuando resulte conveniente.

No se pretende que todas las máquinas tengan necesariamente el mismo diseño mecánico, chasis, motores o configuración. Cada solución deberá adaptarse al trabajo que tenga que realizar.

El proyecto evolucionará en función de los resultados obtenidos, la viabilidad técnica y económica y las necesidades reales.

## 3. Objetivos generales

- Desarrollar robots agrícolas autónomos y modulares.
- Crear una base de software reutilizable.
- Disponer de una aplicación móvil para controlar y gestionar las máquinas.
- Permitir tanto el control manual como el funcionamiento autónomo.
- Simular y validar los sistemas antes de invertir en hardware.
- Facilitar la incorporación de nuevas máquinas y herramientas.
- Aprovechar los conocimientos y componentes desarrollados en etapas anteriores.
- Evaluar continuamente la viabilidad técnica y económica.

## 4. Principios de desarrollo

### 4.1. Empezar por un objetivo concreto

El primer objetivo será desarrollar un robot cortacésped. No se dará por hecho que posteriormente deban construirse todas las máquinas imaginadas.

### 4.2. Mantener abiertas las decisiones

Las soluciones técnicas y mecánicas se elegirán según las necesidades de cada máquina. Las decisiones no confirmadas se mantendrán abiertas hasta disponer de información suficiente.

### 4.3. Simular antes de invertir

Siempre que sea posible, se desarrollarán simulaciones para comprobar el funcionamiento y detectar problemas antes de comprar o construir componentes.

### 4.4. Modularidad y reutilización

Se buscará reutilizar componentes y sistemas cuando aporte ventajas reales, sin forzar una arquitectura común cuando no resulte adecuada.

### 4.5. Seguridad

La seguridad deberá tenerse en cuenta desde las primeras fases de diseño, tanto en el hardware como en el software y en el funcionamiento autónomo.

### 4.6. Inversión progresiva

Se avanzará por etapas, evitando realizar inversiones importantes antes de validar las soluciones.

### 4.7. Aprendizaje y mejora continua

Los resultados de cada etapa servirán para mejorar el software, el diseño y los procesos de desarrollo.

## 5. Plataforma tecnológica común

MaryPeterBot buscará construir una base tecnológica que pueda utilizarse en diferentes máquinas.

Entre los elementos potencialmente compartidos se encuentran:

- Software de control.
- Sistema de comunicaciones.
- Aplicación móvil y de gestión.
- Gestión de sensores y actuadores.
- Sistemas de alimentación y supervisión energética.
- Gestión de errores y seguridad.
- Actualizaciones de software y firmware.
- Registro de datos e históricos.
- Herramientas de simulación y validación.

La reutilización de estos elementos dependerá de su compatibilidad y utilidad en cada máquina.

No se establece como requisito que todos los robots compartan una única plataforma mecánica.

## 6. Posibles líneas de desarrollo

Las siguientes son líneas de trabajo posibles, no compromisos de desarrollo.

### 6.1. Robot cortacésped

Primera máquina que se pretende desarrollar.

Su objetivo será realizar el mantenimiento autónomo de superficies de césped, con control manual y supervisión desde una aplicación móvil.

### 6.2. Robot de mantenimiento del huerto

Posible desarrollo posterior orientado a tareas agrícolas como:

- Eliminación de malas hierbas.
- Revisión del estado de las plantas.
- Detección de problemas.
- Aplicación localizada de tratamientos.
- Siembra y otras tareas de mantenimiento.
- Recolección cuando sea técnicamente viable.

### 6.3. Otras máquinas agrícolas

También se estudiará, si resulta conveniente, el desarrollo de máquinas especializadas, por ejemplo:

- Cultivadores.
- Segadoras.
- Máquinas para el volteo e hilerado del heno.
- Empacadoras de pacas pequeñas.
- Máquinas para recoger y cargar pacas.
- Otras herramientas o máquinas agrícolas.

Cada máquina tendrá sus propios requisitos y se estudiará individualmente.

### 6.4. Nuevas aplicaciones

La arquitectura deberá permitir estudiar nuevas aplicaciones sin que sea necesario modificar todo el sistema.

La lista de posibles máquinas podrá ampliarse, reducirse o cambiar en función de la experiencia y los resultados.

## 7. Control manual y funcionamiento autónomo

Las máquinas deberán contemplar, cuando sus características lo permitan, dos modalidades de funcionamiento:

**Control manual:**
- Manejo desde una aplicación móvil.
- Acciones directas del operador.
- Supervisión del estado de la máquina.
- Parada y gestión de situaciones de seguridad.

**Funcionamiento autónomo:**
- Ejecución de tareas programadas.
- Navegación y control automático cuando corresponda.
- Supervisión de sensores y actuadores.
- Detección de errores y situaciones anómalas.
- Comunicación del estado al sistema de gestión.

Las capacidades concretas dependerán de cada máquina.

## 8. Aplicación de gestión

Se pretende desarrollar una aplicación que permita gestionar diferentes máquinas desde un mismo entorno.

Entre sus posibles funciones estarán:

- Alta y configuración de máquinas.
- Control manual.
- Inicio, pausa y finalización de tareas.
- Supervisión del funcionamiento.
- Consulta de sensores y estados.
- Notificaciones y errores.
- Históricos de actividad.
- Configuración de parámetros.
- Gestión de actualizaciones.
- Administración de varios robots.

La aplicación evolucionará junto con las capacidades de las máquinas.

## 9. Simulación y validación

La simulación será una parte importante del proyecto.

Antes de construir una máquina se intentará validar virtualmente tantos elementos como sea posible:

- Movimiento y comportamiento mecánico.
- Sensores y actuadores.
- Sistemas de control.
- Navegación y autonomía.
- Comunicaciones.
- Gestión de errores y seguridad.
- Interacción con el entorno.
- Aplicación de control y gestión.

La simulación permitirá comparar alternativas, detectar problemas y reducir inversiones innecesarias.

No sustituirá completamente las pruebas físicas, que serán necesarias para validar el comportamiento real.

La simulación deberá ayudar también a determinar qué componentes del inventario disponible pueden aprovecharse y qué hardware adicional sería necesario. El inventario no limitará las alternativas de diseño.

No será obligatorio completar todas las simulaciones o definir toda la arquitectura antes de comenzar a construir o probar un prototipo. Las decisiones se tomarán progresivamente según los resultados y las necesidades del proyecto.

## 10. Evolución del software

El software será uno de los elementos principales y compartidos del proyecto.

Se buscará que pueda evolucionar y mejorar con el tiempo, incorporando nuevas funciones y correcciones.

Las actualizaciones deberán tener en cuenta:

- Compatibilidad con el hardware instalado.
- Compatibilidad entre versiones.
- Seguridad y estabilidad.
- Capacidades reales de cada máquina.
- Posibilidad de recuperación ante errores.

No todas las máquinas tendrán que disponer de las mismas funciones ni recibir necesariamente las mismas actualizaciones.

## 11. Evolución y actualización del hardware

Se estudiará la posibilidad de mejorar las máquinas ya construidas cuando aparezcan componentes o soluciones superiores.

Por ejemplo, si durante el desarrollo de una empacadora se descubre un motor más eficiente que el utilizado en los cortacéspedes, se podrá estudiar si compensa instalarlo también en máquinas anteriores.

La decisión tendrá en cuenta:

- Mejora de rendimiento.
- Reducción del consumo.
- Fiabilidad y durabilidad.
- Compatibilidad eléctrica, mecánica y electrónica.
- Coste del componente y de la instalación.
- Tiempo de parada.
- Disponibilidad de repuestos.
- Beneficio esperado frente al coste.

El objetivo será conocer qué mejoras merecen la pena y en qué máquinas conviene aplicarlas.

No se considerará obligatorio actualizar todos los equipos.

## 12. Energía y alimentación

Se estudiarán diferentes soluciones de alimentación energética según las necesidades de cada máquina.

Se valorarán aspectos como:

- Consumo energético.
- Autonomía.
- Baterías y sistemas de carga.
- Energía solar cuando resulte viable.
- Eficiencia de motores y actuadores.
- Supervisión del estado energético.

No se establece una solución energética única para todas las máquinas.

## 13. Metodología y documentación

El desarrollo se organizará mediante documentación estructurada y control de versiones.

Se utilizará OpenSpec para definir y gestionar cambios funcionales y técnicos.

La documentación deberá reflejar:

- Objetivos y alcance.
- Requisitos.
- Arquitectura.
- Decisiones técnicas.
- Especificaciones.
- Pruebas y validaciones.
- Estado de cada desarrollo.
- Problemas conocidos y limitaciones.

GitHub será la fuente de verdad del proyecto.

Las decisiones importantes deberán quedar documentadas para que puedan ser entendidas y utilizadas por las diferentes herramientas y agentes de IA que participen en el desarrollo.

OpenSpec se utilizará para definir cambios concretos. Sus propuestas podrán revisarse, modificarse o descartarse si las necesidades o decisiones del proyecto evolucionan. No será obligatorio ejecutar todas las propuestas existentes.

## 14. Estrategia de desarrollo y viabilidad

El desarrollo comenzará por el robot cortacésped.

Una vez alcanzados resultados suficientes, se evaluará si tiene sentido continuar con otra máquina, mejorar la existente o detener temporalmente el proyecto.

No se establece un orden obligatorio para las posibles máquinas posteriores.

Al finalizar cada etapa se valorarán:

- Viabilidad técnica.
- Coste de desarrollo y fabricación.
- Beneficio práctico.
- Dificultad de mantenimiento.
- Posibilidades de reutilización.
- Riesgos y limitaciones.
- Tiempo necesario para completar el desarrollo.

El proyecto podrá cambiar de dirección o detenerse si los resultados indican que una solución no es viable o no compensa la inversión.

## 15. Estado actual y roadmap

El proyecto se encuentra en una fase de preparación y consolidación documental.

La prioridad actual es completar y revisar la documentación general, mantener coherentes las decisiones aprobadas y dejar definida la metodología que se utilizará para organizar los trabajos posteriores.

Esta preparación permitirá disponer de una referencia común para el desarrollo, evitar contradicciones entre documentos y facilitar la colaboración entre las distintas herramientas y agentes que participen en MaryPeterBot.

El primer objetivo práctico sigue siendo desarrollar un robot cortacésped autónomo, con control manual y supervisión desde una aplicación móvil.

La documentación es la prioridad actual, sin bloquear otros trabajos; después, la atención pasará a la preparación tecnológica y al estudio de las alternativas de simulación. La simulación servirá para comparar soluciones, validar comportamientos y determinar las necesidades de hardware, sin convertirse en un requisito que obligue a completar toda la arquitectura antes de comenzar las pruebas físicas.

El roadmap general contempla las siguientes etapas:

### 15.1. Preparación documental y metodológica

Completar y revisar la documentación general del proyecto.

- Mantener alineados el README, el documento inicial y el roadmap.
- Reflejar correctamente las decisiones aprobadas.
- Diferenciar las decisiones, propuestas y aspectos pendientes.
- Consolidar las reglas de trabajo y la metodología de desarrollo.
- Comprobar que la documentación permite entender el alcance y el estado real del proyecto.

### 15.2. Preparación tecnológica y simulación

Estudiar las tecnologías, herramientas y arquitecturas que puedan utilizarse en el proyecto.

Definir una estrategia de simulación que permita comparar alternativas, probar soluciones y detectar necesidades antes de realizar inversiones importantes.

### 15.3. Primer robot: cortacésped

Desarrollar y validar el primer robot cortacésped autónomo, incluyendo los sistemas necesarios para su funcionamiento, control, seguridad y supervisión.

Será el primer objetivo práctico del proyecto, pero su diseño podrá evolucionar según los resultados de las pruebas y simulaciones.

### 15.4. Evaluación y evolución de la plataforma

Analizar los resultados obtenidos con el primer robot.

Identificar qué tecnologías, componentes y sistemas pueden reutilizarse, qué aspectos deben mejorarse y qué cambios pueden aportar ventajas a las máquinas existentes y futuras.

### 15.5. Nuevas máquinas y aplicaciones agrícolas

Estudiar y desarrollar nuevas máquinas o aplicaciones cuando exista una necesidad y su viabilidad técnica y económica lo justifique.

No se establece un orden obligatorio para estas posibles máquinas. Se decidirá en cada momento qué desarrollo aporta más valor o si conviene continuar mejorando la plataforma existente.

### 15.6. Mejora continua

Mantener una evolución constante del software, hardware, seguridad, eficiencia y capacidades de las máquinas.

Evaluar periódicamente las nuevas tecnologías y las posibilidades de actualización de los equipos existentes.

### 15.7. Flexibilidad del roadmap

Estas etapas representan una orientación general, no una secuencia rígida ni un calendario cerrado.

Podrán solaparse, cambiar de orden, modificarse, ampliarse o descartarse según los resultados obtenidos y las necesidades del proyecto.

No será necesario completar íntegramente una etapa para comenzar trabajos de otra cuando tenga sentido hacerlo.

El roadmap se revisará y actualizará a medida que avance el proyecto.

### 15.8. Propuestas técnicas pendientes

En el repositorio existen propuestas OpenSpec relacionadas con prototipos y desarrollos concretos.

Estas propuestas deberán revisarse teniendo en cuenta la evolución del proyecto y las decisiones más recientes. Su existencia no implica que deban ejecutarse inmediatamente ni que constituyan el siguiente paso obligatorio.

## 16. Aspectos pendientes

Quedan por definir y validar numerosos aspectos técnicos, entre ellos:

- Arquitectura general del software.
- Arquitectura electrónica.
- Selección de controladores.
- Sistemas de comunicación.
- Navegación y localización.
- Sensores y actuadores.
- Alimentación energética.
- Diseño mecánico del cortacésped.
- Arquitectura y herramientas de simulación.
- Aplicación móvil y de gestión.
- Criterios de compatibilidad y actualización.
- Criterios de validación y pruebas físicas.

Las decisiones se tomarán progresivamente y se documentarán cuando estén suficientemente justificadas.

## 17. Criterio general de éxito

MaryPeterBot será un proyecto satisfactorio si consigue desarrollar soluciones agrícolas útiles, seguras y económicamente razonables, aprovechando los conocimientos y la tecnología creados durante el proceso.

No se medirá el éxito por la cantidad de máquinas construidas, sino por la utilidad, viabilidad y calidad de las soluciones que finalmente se desarrollen.