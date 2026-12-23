# Inventario de hardware

**Proyecto:** Robot cortacésped autónomo  
**Estado:** Inventario recopilado a partir del material comunicado; pendiente de comprobación física  
**Última actualización:** 2026-12-23

Este documento recoge el material que se comunicó en el inventario previo del proyecto. Las cantidades y descripciones se conservan como datos comunicados, no como una comprobación de que todos los elementos sigan disponibles o funcionen. Los modelos, revisiones, valores eléctricos y compatibilidad que no constan quedan pendientes de identificación.

Antes de diseñar circuitos, asignar pines o conectar componentes, se deberá comprobar físicamente el material y sus características. No se debe inferir un modelo de placa, un valor de resistencia ni la capacidad de una fuente de alimentación.

## Control y computación

| Elemento | Cantidad comunicada | Modelo / características | Estado y observaciones |
|---|---:|---|---|
| Placas ESP32 | 5 | Modelo exacto pendiente | Cantidad comunicada; comprobar disponibilidad e identificar cada placa. Identificar la placa elegida antes de asignar GPIO. |
| Arduino | 1 | Arduino Uno | Modelo indicado en el inventario previo; comprobar físicamente que corresponde a ese modelo. No se considera necesario para la propuesta P1 actual. |
| Raspberry Pi | 1 | Model B; revisión exacta pendiente | Modelo indicado en el inventario previo; comprobar revisión y disponibilidad. No se considera necesaria para la propuesta P1 actual. |

## Electrónica y montaje

| Elemento | Cantidad comunicada | Modelo / características | Estado y observaciones |
|---|---:|---|---|
| Protoboard | 1 | Tamaño/modelo pendiente | Elemento comunicado; comprobar tamaño y estado. |
| Cables Dupont | 1 lote | Tipos y cantidades por comprobar | Elementos comunicados; comprobar tipos y cantidades. |
| Resistencias | 1 lote | Valores y cantidades pendientes | Elementos comunicados; identificar valores antes de conectar LEDs u otros componentes. |
| Módulo de relé | 1 | Un canal; modelo y tensión de bobina pendientes | Elemento comunicado; identificar características antes de valorar su uso. |
| Pulsadores | 5 | Tipo pendiente | Elementos comunicados; comprobar tipo y estado. |
| Trimmers/potenciómetros | 3 | Valores pendientes | Elementos comunicados; identificar valores y tipo. |
| LEDs | 1 lote | Varios colores; aproximadamente 5 mm según la descripción previa | Elementos comunicados; comprobar cantidad, colores y características eléctricas. |
| Componentes pequeños sin identificar | 2 | Sin identificar | No asignarles un uso hasta identificarlos. |

## Alimentación y conexión al ordenador

| Elemento | Cantidad comunicada | Modelo / características | Estado y observaciones |
|---|---:|---|---|
| Portapilas | 1 | Para 3 pilas AA; 4,5 V nominales sin carga | Elemento comunicado; comprobar estado. No asumir que sea adecuado para alimentar directamente una placa ESP32. |
| Cable USB para programar ESP32 | Pendiente | Conector, cantidad y capacidad de datos desconocidos | No consta un cable de datos confirmado. Comprobar que se dispone de uno compatible para programar y utilizar el monitor serie. |
| Fuente/cargador USB | Pendiente | Características desconocidas | No consta una fuente/cargador confirmado; comprobar disponibilidad y especificaciones si se necesita. |

## Resumen y comprobaciones pendientes

El inventario comunicado incluye placas ESP32, un Arduino Uno, una Raspberry Pi Model B, componentes electrónicos de montaje y un portapilas. Esta relación sirve como referencia del material que podría estar disponible, pero no sustituye la comprobación física.

Antes de seleccionar componentes para cualquier prototipo será necesario:

- Confirmar qué elementos siguen disponibles y en qué estado.
- Identificar el modelo exacto y la revisión de la placa ESP32 que se vaya a utilizar.
- Confirmar el modelo/revisión del Arduino y de la Raspberry Pi.
- Identificar los valores y cantidades de las resistencias.
- Comprobar cantidad y características de los LEDs.
- Identificar el módulo de relé, los pulsadores, los potenciómetros y los dos componentes pequeños.
- Comprobar los tipos y cantidades de cables Dupont y la protoboard.
- Confirmar la disponibilidad de un cable USB con transferencia de datos.
- Comprobar las características de cualquier fuente antes de conectar equipos.

No se ha confirmado un circuito concreto, una asignación de GPIO ni que el portapilas sea una alimentación apropiada para la placa ESP32. Esos datos deberán verificarse antes de realizar conexiones.

El inventario no determina la arquitectura del robot ni limita las alternativas de diseño. La propuesta OpenSpec P1 se mantiene aplazada conforme a la decisión D-008; este inventario no supone reactivar sus tareas ni aprobar el uso de estos componentes.
