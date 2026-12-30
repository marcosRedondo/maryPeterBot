# Design

## Context

Ver `proposal.md` para el motivo y `specs/simulacion-terreno/spec.md` para lo que debe cumplirse. El repositorio aún no contiene código. El equipo de desarrollo actual usa Windows con gráfica integrada, por lo que el mundo debe ser ligero.

El primer escenario parte de los croquis de las parcelas disponibles, pero su finalidad es probar la viabilidad del robot, no reproducir fielmente el terreno real. Puede ser más grande que las parcelas físicas y simplificar o ampliar elementos para crear pruebas útiles. Las superficies catastrales y las superficies de diseño de los requisitos no fijan la escala ni las dimensiones del mundo simulado. La escala la fija la zona baja, de unos 1.000 m² orientativos. La zona alta usa la misma escala, calculada con el lado que comparten, y queda en unos 810 m². Se pueden cambiar si conviene para las pruebas. Las medidas serán aproximadas y se identificarán como estimaciones.

El escenario debe conservar una escala métrica coherente: todas las dimensiones se expresan en metros dentro de un mismo sistema de coordenadas. Esto permite que distancias, velocidades y movimientos tengan sentido en Webots. No se busca precisión topográfica.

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
- **Mapa en JSON independiente de Webots.** Describe el terreno, no la simulación: unidades en metros, ejes declarados, versión del formato y elementos con identificador, zona o parcela, tipo (contorno, zona de trabajo, obstáculo, zona prohibida, rampa o acceso), geometría y origen de la geometría (estimación de diseño o medida). La superficie de diseño de cada zona (900 y 1.000 m²) es un dato de referencia propio, separado de la geometría y de las dimensiones reales; no es una medición. Las mediciones reales se guardan aparte, con el elemento, la dimensión, el valor en metros y la fecha. Se admiten las formas necesarias para describir el escenario, como rectángulos y cuadrados, círculos, líneas o segmentos y polígonos sencillos. Las líneas o segmentos pueden representar elementos lineales y recorridos; una curva puede aproximarse mediante varios segmentos unidos. Los recorridos con anchura deben guardar también esa anchura. Colores, alturas de representación y demás datos de Webots quedan en el generador. El formato no debe incorporar supuestos exclusivos de estas dos parcelas ni de un robot concreto.
- **Dimensiones aproximadas, escala coherente.** El escenario se dimensiona para que las pruebas sean útiles. No se fuerza el área de los contornos para que coincida con 900/1.000 m² ni con otras superficies reales. Las dimensiones se mantienen coherentes entre todos los elementos del mapa y las geometrías escaladas o dibujadas sin mediciones se identifican como estimaciones de diseño.
- **Generador solo con la biblioteca estándar de Python**, para no instalar paquetes adicionales.
- **Geometrías básicas y ligeras:** parcelas, caseta, invernadero y otros elementos construidos pueden representarse con rectángulos o cuadrados; árboles y obstáculos redondos, con círculos (cilindros en la representación 3D); paredes, regueras y recorridos, con líneas o segmentos; contornos irregulares y zonas prohibidas, con polígonos sencillos. No se requieren modelos 3D complejos.
- **Contenido inicial:**
  - Zona inferior: invernadero, caseta, pérgola con parra, parras, frambuesas, nogal, membrillo, reguera, puerta y entrada de la rampa.
  - Zona superior: avellano, árboles, depósitos, reguera y entrada de la rampa. El árbol de la huerta vecina no es un obstáculo, porque sus ramas están altas; su sombra se tratará más adelante.
  - Entre ambas: la rampa curva, de **1,5 m de anchura de diseño**, pegada a la pared, como zona de paso y de corte, representada plana. Su trazado curvo se aproximará mediante varios segmentos rectos unidos, manteniendo esa anchura.
  - Una zona de trabajo inicial por cada zona de terreno y otra para la rampa.
- **Privacidad:** el repositorio es público. El mapa usa coordenadas locales y formas simplificadas. No se suben coordenadas geográficas, referencias catastrales, capturas, archivos del catastro ni coordenadas en píxeles.

## Procedimiento de elaboración del mapa

Como referencia hay dos croquis orientativos: [parcela de abajo](croquis/parcela-abajo.png) y [parcela de arriba](croquis/parcela-arriba.png). Son esquemas de partida, no medidas reales ni límites obligatorios del escenario. El croquis superior dibuja el recorrido de la rampa, pegada a la pared entre las dos zonas: el extremo A está en la zona alta y el B baja a la zona baja, donde conecta con la entrada marcada en su croquis.

1. Partir de los croquis y, si ayudan a reconocer la distribución, de capturas o anotaciones de referencia. Las capturas y anotaciones privadas se guardan fuera del repositorio.
2. Dibujar los contornos y colocar los elementos con dimensiones aproximadas en metros, partiendo del [croquis conjunto](croquis/conjunto.png), que tiene las dos zonas a la misma escala y una barra de 10 m. Los croquis de cada zona no están a la misma escala: sirven para identificar elementos, no para dimensionar. Se puede ampliar, simplificar o desplazar la geometría para conseguir un escenario claro y útil para las pruebas.
3. Mantener un único sistema de coordenadas y una escala coherente para todo el escenario. No es necesario calcular la escala a partir de superficies catastrales ni hacer coincidir los contornos con los 900 y 1.000 m² de diseño.
4. Representar la rampa curva conectando las entradas de ambas zonas, siguiendo el recorrido indicado en el croquis y con una anchura de diseño de **1,5 m**. La curva puede aproximarse mediante segmentos rectos unidos; la aproximación afecta al trazado, no a la anchura.
5. Revisar visualmente el mundo generado y ajustar el escenario si su tamaño, distribución o elementos dificultan las pruebas.
6. Si más adelante se toman medidas reales, registrarlas como tales sin alterar artificialmente su valor. Se podrán usar para mejorar este escenario, pero no son requisito para completar la primera simulación.

Las dimensiones del primer escenario son parámetros de prueba, no requisitos permanentes del robot. Un escenario futuro podrá tener una forma, tamaño, obstáculos, accesos y distribución completamente diferentes.

## Risks / Trade-offs

- [Las dimensiones aproximadas pueden no representar el terreno físico] → Es intencionado para esta fase; identificar las estimaciones y reservar las mediciones reales para cuando aporten valor.
- [Las estimaciones pueden confundirse con medidas] → Marcar su origen en el mapa y en su documentación.
- [Webots puede ir lento con la gráfica integrada] → Sin texturas ni sombras, y con geometrías simples.
- [Un escenario inspirado en las parcelas puede condicionar indebidamente el diseño] → Mantener el formato del mapa independiente del robot y comprobar más adelante el comportamiento con otros escenarios.

## Open Questions

- ¿Qué versión de Webots está instalada? Anotarla al generar el primer mundo.
