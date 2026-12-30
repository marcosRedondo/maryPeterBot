# Spec Delta

## Purpose

Define cómo se representa un escenario de terreno para desarrollar y validar el software del robot en simulación. El primer escenario estará inspirado en las parcelas disponibles, pero no será una reproducción exacta ni limitará los terrenos que podrán simularse en el futuro.

## ADDED Requirements

### Requirement: Mapa del terreno

El mapa SHALL describir el escenario mediante zonas o parcelas, contornos, zonas de trabajo, obstáculos, accesos y zonas prohibidas, usando un único sistema de metros y coordenadas locales.

#### Scenario: Consulta de un elemento
- **WHEN** se abre el archivo de mapa
- **THEN** cada elemento tiene identificador, zona, nombre, tipo, geometría y la indicación de si sus dimensiones son estimaciones de diseño o proceden de medidas

#### Scenario: Sin datos de localización
- **WHEN** se revisa el contenido publicado de la simulación
- **THEN** no contiene coordenadas geográficas, referencias catastrales ni imágenes aéreas privadas del terreno

#### Scenario: Escenario ampliado o simplificado
- **WHEN** se prepara el primer escenario de pruebas
- **THEN** sus contornos y elementos pueden ampliarse, simplificarse o ajustarse para facilitar pruebas representativas, sin obligación de reproducir las parcelas reales

### Requirement: Escala métrica coherente

El mapa SHALL expresar todas las dimensiones en metros y mantener una escala coherente dentro del escenario, sin imponer que las superficies coincidan con datos catastrales o superficies de diseño de las parcelas reales.

#### Scenario: Dimensiones aproximadas
- **WHEN** se define la geometría inicial sin mediciones reales
- **THEN** las dimensiones se eligen como estimaciones adecuadas para las pruebas, con la escala fijada por la zona baja (unos 1.000 m² orientativos) y aplicada también a la zona alta, no se exige que las áreas sean 900 m² y 1.000 m², y las geometrías se identifican como estimaciones de diseño, con la superficie de referencia guardada aparte

#### Scenario: Incorporación de medidas reales
- **WHEN** se incorpora una medición real
- **THEN** se conserva su valor tal como se tomó, aunque no coincida con las superficies de diseño, y se identifica qué geometría está respaldada por esa medición

### Requirement: Rampa entre zonas

El mapa SHALL incluir la rampa curva que une las dos zonas de terreno del primer escenario.

#### Scenario: Conexión
- **WHEN** se revisa la rampa en el mapa
- **THEN** conecta sin huecos las entradas de ambas zonas, sigue el recorrido indicado en los croquis, va pegada a la pared y tiene una anchura inicial aproximada de 1,5 m

### Requirement: Mapa independiente del simulador y del robot

El formato del mapa SHALL ser independiente de Webots y no impondrá una forma, tamaño, distribución ni configuración de robot concretos.

#### Scenario: Lectura sin Webots
- **WHEN** un programa lee el mapa sin tener Webots instalado
- **THEN** obtiene las zonas, la rampa, las zonas de trabajo, los obstáculos y las zonas prohibidas sin interpretar datos propios del simulador

#### Scenario: Terreno diferente
- **WHEN** se crea otro mapa para un terreno con forma y distribución diferentes
- **THEN** el formato permite describirlo sin modificar el esquema por depender del primer escenario

### Requirement: Mundo generado desde el mapa

El generador SHALL crear el mundo de Webots a partir del mapa, sin edición manual posterior.

#### Scenario: Cambio de una dimensión
- **WHEN** se modifica la posición o el tamaño de un elemento del mapa y se ejecuta el generador
- **THEN** el mundo generado refleja el cambio

#### Scenario: Mapa no válido
- **WHEN** falta un dato obligatorio de un elemento
- **THEN** el generador informa del error y no sobrescribe el mundo anterior

### Requirement: Contenido del mundo

El mundo SHALL mostrar las dos zonas del primer escenario unidas por la rampa, todo plano, con los elementos del mapa distinguibles.

#### Scenario: Apertura en Webots
- **WHEN** se abre el mundo generado en Webots
- **THEN** carga sin errores y muestra ambas zonas y la rampa, con sus obstáculos y zonas prohibidas
