# Spec Delta

## Purpose

Define cómo se representa el terreno de prueba para desarrollar y validar el software del robot en simulación.

## ADDED Requirements

### Requirement: Mapa del terreno
El mapa SHALL describir las dos parcelas y la rampa en un mismo sistema de metros y coordenadas locales, con contornos, zonas de trabajo, obstáculos y zonas prohibidas.

#### Scenario: Consulta de un elemento
- **WHEN** se abre el archivo de mapa
- **THEN** cada elemento tiene identificador, parcela o rampa, nombre, tipo, geometría y la indicación de si su geometría es una estimación de diseño o medida

#### Scenario: Sin datos de localización
- **WHEN** se revisa el contenido publicado de la simulación
- **THEN** no contiene coordenadas geográficas, referencias catastrales ni imágenes aéreas del terreno

### Requirement: Escala de diseño
El mapa SHALL usar las superficies de diseño de los requisitos como referencia de la estimación inicial, diferenciada de las medidas reales.

#### Scenario: Superficie de la estimación inicial
- **WHEN** se calcula el área de un contorno sin mediciones reales
- **THEN** es de 900 m² en la parcela superior o de 1.000 m² en la inferior, con una desviación máxima del 2 %, y el contorno está identificado como estimación de diseño

#### Scenario: Medida real que no coincide con el diseño
- **WHEN** se incorpora una medición y el área resultante difiere de la superficie de diseño
- **THEN** el mapa conserva la medida real sin ajustarla a la superficie de diseño, y la superficie de diseño se mantiene como referencia aparte

### Requirement: Rampa entre parcelas
El mapa SHALL incluir la rampa curva que une las dos parcelas.

#### Scenario: Conexión
- **WHEN** se revisa la rampa en el mapa
- **THEN** une sin huecos la entrada de cada parcela, sigue el recorrido confirmado por la persona responsable y va pegada a la pared y tiene una anchura de unos 1,5 m

### Requirement: Mapa independiente del simulador
El formato del mapa SHALL ser independiente de Webots.

#### Scenario: Lectura sin Webots
- **WHEN** un programa lee el mapa sin tener Webots instalado
- **THEN** obtiene las parcelas, la rampa, las zonas de trabajo, los obstáculos y las zonas prohibidas sin interpretar datos propios del simulador

### Requirement: Mundo generado desde el mapa
El generador SHALL crear el mundo de Webots a partir del mapa, sin edición manual posterior.

#### Scenario: Cambio de una medida
- **WHEN** se modifica la posición o el tamaño de un elemento del mapa y se ejecuta el generador
- **THEN** el mundo generado refleja el cambio

#### Scenario: Mapa no válido
- **WHEN** falta un dato obligatorio de un elemento
- **THEN** el generador informa del error y no sobrescribe el mundo anterior

### Requirement: Contenido del mundo
El mundo SHALL mostrar las dos parcelas unidas por la rampa, todo plano, con los elementos del mapa distinguibles.

#### Scenario: Apertura en Webots
- **WHEN** se abre el mundo generado en Webots
- **THEN** carga sin errores y muestra ambas parcelas y la rampa, con sus obstáculos y zonas prohibidas
