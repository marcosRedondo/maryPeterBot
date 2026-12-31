# simulacion-terreno Specification

## Purpose

Define cómo se representa un escenario de terreno para desarrollar y validar el software del robot en simulación. El primer escenario estará inspirado en las parcelas disponibles, pero no será una reproducción exacta ni limitará los terrenos que podrán simularse en el futuro.

## Requirements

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
- **THEN** las dimensiones se eligen como estimaciones adecuadas para las pruebas, ajustando la geometría y las proporciones del primer escenario a la imagen conjunta adjunta y a su referencia gráfica para estimar dimensiones en metros; esa referencia solo se aplica a este escenario y no fija la escala de otros mapas; no se exige que las áreas coincidan con superficies catastrales o superficies de diseño, y las geometrías no respaldadas por mediciones se identifican como estimaciones

#### Scenario: Incorporación de medidas reales
- **WHEN** se incorpora una medición real
- **THEN** se conserva su valor tal como se tomó, aunque no coincida con las superficies de diseño, y se identifica qué geometría está respaldada por esa medición

### Requirement: Geometrías básicas

El mapa SHALL permitir representar los elementos del terreno mediante geometrías sencillas y combinables, sin exigir modelos tridimensionales complejos.

#### Scenario: Elementos rectangulares
- **WHEN** se representa una parcela, caseta, invernadero u otro elemento de planta rectangular
- **THEN** se puede describir mediante un rectángulo o cuadrado definido en metros

#### Scenario: Elementos circulares
- **WHEN** se representa un árbol, arbusto u obstáculo redondo
- **THEN** se puede describir mediante un círculo definido en metros

#### Scenario: Elementos lineales y recorridos
- **WHEN** se representa una pared, reguera, límite lineal o recorrido
- **THEN** se puede describir mediante líneas o segmentos; una curva puede aproximarse con varios segmentos rectos unidos

#### Scenario: Contornos y zonas irregulares
- **WHEN** se representa un contorno irregular o una zona prohibida
- **THEN** se puede describir mediante un polígono sencillo

### Requirement: Rampa entre zonas

El mapa SHALL incluir un camino curvo y plano que conecta las dos zonas del primer escenario y representa la rampa, con una anchura de diseño de 1,5 m en este escenario. El formato no SHALL imponer esa anchura a otros terrenos.

#### Scenario: Conexión
- **WHEN** se revisa la rampa en el mapa
- **THEN** conecta sin huecos las entradas de ambas zonas, sigue el recorrido indicado en la imagen conjunta, va pegado a la pared, es plano y tiene 1,5 m de anchura de diseño en este escenario; sus bordes están delimitados por obstáculos, sus dos entradas quedan abiertas y los obstáculos no reducen su anchura libre de 1,5 m; el trazado curvo puede aproximarse mediante segmentos rectos unidos sin alterar esa anchura

#### Scenario: Separación entre parcelas
- **WHEN** se busca un paso de una parcela a la otra
- **THEN** la separación entre ellas solo se puede cruzar por el camino, y el resto de cada parcela sigue siendo transitable salvo sus propios obstáculos y zonas prohibidas

### Requirement: Mapa independiente del simulador y del robot

El formato del mapa SHALL ser independiente de Webots y no impondrá una forma, tamaño, distribución ni configuración de robot concretos.

#### Scenario: Lectura sin Webots
- **WHEN** un programa lee el mapa sin tener Webots instalado
- **THEN** obtiene las zonas, la rampa, las zonas de trabajo, los obstáculos y las zonas prohibidas sin interpretar datos propios del simulador

#### Scenario: Terreno diferente
- **WHEN** se crea otro mapa para un terreno con forma, distribución, dimensiones o escala diferentes
- **THEN** el formato permite describirlo sin modificar el esquema por depender del primer escenario ni heredar la escala o las dimensiones del primero

### Requirement: Mundo generado desde el mapa

El generador SHALL crear el mundo de Webots a partir del mapa, sin edición manual posterior.

#### Scenario: Cambio de una dimensión
- **WHEN** se modifica la posición o el tamaño de un elemento del mapa y se ejecuta el generador
- **THEN** el mundo generado refleja el cambio

#### Scenario: Mapa no válido
- **WHEN** falta un dato obligatorio de un elemento
- **THEN** el generador informa del error y no sobrescribe el mundo anterior

### Requirement: Contenido del mundo

El mundo SHALL mostrar las dos zonas del primer escenario a la misma altura y conectadas por el camino plano que representa la rampa, con los elementos, los obstáculos laterales, la separación entre parcelas y las zonas prohibidas distinguibles.

#### Scenario: Apertura en Webots
- **WHEN** se abre el mundo generado en Webots
- **THEN** carga sin errores y muestra ambas zonas y la rampa, con sus obstáculos y zonas prohibidas

#### Scenario: Copa del árbol vecino
- **WHEN** se genera el mundo con el árbol de la huerta vecina
- **THEN** su copa aparece elevada y proyecta sombra visual sin crear un obstáculo de colisión en el suelo
