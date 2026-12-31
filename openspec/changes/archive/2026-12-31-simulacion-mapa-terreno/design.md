# Design

## Context

Ver `proposal.md` para el motivo y `specs/simulacion-terreno/spec.md` para lo que debe cumplirse. El repositorio aún no contiene código. El equipo de desarrollo actual usa Windows con gráfica integrada, por lo que el mundo debe ser ligero.

La representación plana de ambas parcelas a la misma altura es una simplificación exclusiva de esta primera simulación. El terreno físico tiene dos niveles unidos por una rampa; esta fase no modifica ese hecho ni descarta simular desniveles o pendientes en fases posteriores. Se aplaza esa complejidad para validar primero el mapa y el movimiento sobre una superficie plana.

El primer escenario parte de la imagen conjunta de los dos terrenos adjunta a esta propuesta. Su geometría y proporciones se ajustarán visualmente a esa imagen, utilizando su referencia gráfica para estimar dimensiones en metros. La imagen es una referencia para construir este escenario, no una escala obligatoria del formato ni del simulador. Cada escenario futuro podrá tener sus propias dimensiones, proporciones y escala métrica. Las superficies catastrales y las superficies de diseño de los requisitos no fijan la geometría ni la escala. El escenario podrá simplificarse, ampliarse o modificarse para crear pruebas útiles; las dimensiones no respaldadas por mediciones se identificarán como estimaciones.

Cada mapa debe conservar una escala métrica coherente dentro de su propio sistema de coordenadas: todas las dimensiones se expresan en metros. La escala y las dimensiones pertenecen al escenario concreto y no son valores globales impuestos por el formato. Esto permite que distancias, velocidades y movimientos tengan sentido en Webots. No se busca precisión topográfica.

## Goals / Non-Goals

**Goals:**
- Corregir una medida en un solo sitio y volver a generar el mundo.
- Disponer de un escenario suficientemente amplio y variado para probar situaciones representativas.
- Que la persona responsable reconozca la inspiración del terreno, aunque el escenario esté simplificado o ampliado.
- Mantener el mapa independiente del robot y del simulador, para poder usar otros escenarios en el futuro.

**Non-Goals:**
- Reproducir exactamente las parcelas reales.
- Ajustar los contornos a superficies catastrales o de diseño.
- Precisión topográfica o realismo visual.
- Decidir la estrategia de simulación de motores, sensores o energía.

## Decisions

- **El mapa es la fuente y el mundo se genera.** El mundo no se edita a mano. Así el mapa podrá usarse también para describir zonas, obstáculos y accesos sin depender de Webots (D-015).
- **Mapa en JSON independiente de Webots.** Describe el terreno, no la simulación: unidades en metros, ejes declarados, versión del formato y elementos con identificador, zona o parcela, tipo (contorno, zona de trabajo, zona transitable/camino, obstáculo, zona prohibida, acceso o conexión), geometría y origen de la geometría (estimación de diseño o medida). La superficie de diseño de cada zona (900 y 1.000 m²) es un dato de referencia propio, separado de la geometría y de las dimensiones reales; no es una medición. Las mediciones reales se guardan aparte, con el elemento, la dimensión, el valor en metros y la fecha. Se admiten las formas necesarias para describir el escenario, como rectángulos y cuadrados, círculos, líneas o segmentos y polígonos sencillos. Las líneas o segmentos pueden representar elementos lineales y recorridos; una curva puede aproximarse mediante varios segmentos unidos. Los recorridos con anchura deben guardar también esa anchura. Colores, alturas de representación y demás datos de Webots quedan en el generador. El formato no debe incorporar supuestos exclusivos de estas dos parcelas ni de un robot concreto.
- **Dimensiones aproximadas, escala coherente.** El escenario se dimensiona para que las pruebas sean útiles. No se fuerza el área de los contornos para que coincida con 900/1.000 m² ni con otras superficies reales. Las dimensiones se mantienen coherentes entre todos los elementos del mapa y las geometrías escaladas o dibujadas sin mediciones se identifican como estimaciones de diseño.
- **Generador solo con la biblioteca estándar de Python**, para no instalar paquetes adicionales.
- **Geometrías básicas y ligeras:** parcelas, caseta, invernadero y otros elementos construidos pueden representarse con rectángulos o cuadrados; árboles y obstáculos redondos, con círculos (cilindros en la representación 3D); paredes, regueras y recorridos, con líneas o segmentos; contornos irregulares y zonas prohibidas, con polígonos sencillos. No se requieren modelos 3D complejos.
- **Contenido inicial:**
  - Zona inferior: invernadero, caseta, pérgola con parra, parras, frambuesas, nogal, membrillo, reguera, puerta y entrada de la rampa.
  - Zona superior: avellano, árboles, depósitos, reguera y entrada de la rampa. El árbol de la huerta vecina se representa con una copa elevada sin colisión en el suelo. Su sombra es visual y no se calcula su efecto sobre el robot o la energía.
  - Entre ambas: el camino curvo que representa la rampa, de **1,5 m de anchura de diseño** en este escenario, pegado a la pared y representado completamente plano, sin desnivel ni pendiente. El camino será una zona transitable y podrá ser también zona de trabajo/corte. La separación entre las dos parcelas no se puede cruzar salvo por el camino. Los bordes del camino se delimitan con obstáculos, sus dos entradas quedan abiertas y los obstáculos no reducen su anchura libre de 1,5 m. El resto de cada parcela sigue siendo transitable, salvo sus propios obstáculos y zonas prohibidas. El trazado curvo podrá aproximarse mediante varios segmentos rectos unidos, manteniendo la anchura.
  - Una zona de trabajo inicial por cada zona de terreno y, si procede, también sobre el camino de conexión. El camino transitable, sus obstáculos laterales y la separación entre parcelas deben quedar diferenciados en el mapa.
- **Privacidad:** el repositorio es público. El mapa usa coordenadas locales y formas simplificadas. No se suben coordenadas geográficas, referencias catastrales, capturas, archivos del catastro ni coordenadas en píxeles.

## Procedimiento de elaboración del mapa

Como referencia hay dos croquis orientativos: [parcela de abajo](croquis/parcela-abajo.png) y [parcela de arriba](croquis/parcela-arriba.png). Son esquemas de partida, no medidas reales ni límites obligatorios del escenario. El croquis superior dibuja el recorrido de la rampa, pegada a la pared entre las dos zonas: el extremo A está en la zona alta y el B baja a la zona baja, donde conecta con la entrada marcada en su croquis.

1. Partir de los croquis y, si ayudan a reconocer la distribución, de capturas o anotaciones de referencia. Las capturas y anotaciones privadas se guardan fuera del repositorio.
2. Dibujar los contornos y colocar los elementos con dimensiones aproximadas en metros, partiendo de la [imagen conjunta](croquis/conjunto.png), que muestra los dos terrenos en una misma composición y contiene una referencia gráfica de 10 m. Ajustar a ella la geometría y las proporciones de este primer escenario. Esta referencia no fija la escala de otros escenarios: cada mapa futuro podrá definir sus propias dimensiones y escala. Se puede ampliar, simplificar o desplazar la geometría para conseguir un escenario claro y útil para las pruebas.
3. Mantener un único sistema de coordenadas y una escala métrica coherente para todo este escenario. La imagen conjunta es la referencia visual para estimar sus dimensiones; no calcular la escala a partir de superficies catastrales ni hacer coincidir los contornos con los 900 y 1.000 m² de diseño. El formato debe permitir que otros mapas utilicen escalas y dimensiones diferentes.
4. Representar la rampa como un camino curvo y plano que conecta las entradas de ambas zonas, siguiendo el recorrido indicado en la imagen conjunta y con una anchura de diseño de **1,5 m** en este escenario. La separación entre las dos parcelas no se puede cruzar salvo por el camino. Los bordes del camino se delimitan con obstáculos, sus dos entradas quedan abiertas y los obstáculos no reducen su anchura libre de 1,5 m. La curva puede aproximarse mediante segmentos rectos unidos; la aproximación afecta al trazado, no a la anchura. No representar pendiente ni desnivel en esta fase.
5. Revisar visualmente el mundo generado y ajustar el escenario si su tamaño, distribución o elementos dificultan las pruebas.
6. Si más adelante se toman medidas reales, registrarlas como tales sin alterar artificialmente su valor. Se podrán usar para mejorar este escenario, pero no son requisito para completar la primera simulación.

Las dimensiones del primer escenario son parámetros de prueba, no requisitos permanentes del robot. Un escenario futuro podrá tener una forma, tamaño, obstáculos, accesos y distribución completamente diferentes.

## Risks / Trade-offs

- [Las dimensiones aproximadas pueden no representar el terreno físico] → Es intencionado para esta fase; identificar las estimaciones y reservar las mediciones reales para cuando aporten valor.
- [Las estimaciones pueden confundirse con medidas] → Marcar su origen en el mapa y en su documentación.
- [Webots puede ir lento con la gráfica integrada] → Usar geometrías simples y evitar texturas. Comprobar la fluidez con las sombras visuales activadas.
- [Un escenario inspirado en las parcelas puede condicionar indebidamente el diseño] → Mantener el formato del mapa independiente del robot y comprobar más adelante el comportamiento con otros escenarios.

## Open Questions

- ¿Qué versión de Webots está instalada? Anotarla al generar el primer mundo.
