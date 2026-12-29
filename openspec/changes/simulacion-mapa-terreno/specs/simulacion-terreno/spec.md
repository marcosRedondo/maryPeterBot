# Spec Delta

## Purpose

Define cómo se representa el terreno de prueba para desarrollar y validar el software del robot en simulación.

## ADDED Requirements

### Requirement: Mapa del terreno
El mapa SHALL describir cada parcela en metros y coordenadas locales, con su contorno, sus obstáculos y sus zonas prohibidas.

#### Scenario: Consulta de un elemento
- **WHEN** se abre el archivo de mapa
- **THEN** cada elemento tiene parcela, nombre, tipo, geometría y la indicación de si su medida es estimada o medida

#### Scenario: Sin datos de localización
- **WHEN** se revisa el contenido publicado de la simulación
- **THEN** no contiene coordenadas geográficas, referencias catastrales ni imágenes aéreas del terreno

### Requirement: Mundo generado desde el mapa
El generador SHALL crear el mundo de Webots a partir del mapa, sin edición manual posterior.

#### Scenario: Cambio de una medida
- **WHEN** se modifica la posición o el tamaño de un elemento del mapa y se ejecuta el generador
- **THEN** el mundo generado refleja el cambio

#### Scenario: Mapa no válido
- **WHEN** falta un dato obligatorio de un elemento
- **THEN** el generador informa del error y no sobrescribe el mundo anterior

### Requirement: Contenido del mundo
El mundo SHALL mostrar las dos parcelas, planas y separadas, con todos los elementos del mapa distinguibles.

#### Scenario: Apertura en Webots
- **WHEN** se abre el mundo generado en Webots
- **THEN** carga sin errores y muestra ambas parcelas con sus obstáculos y zonas prohibidas
