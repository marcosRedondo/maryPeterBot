# Design

## Context

Ver `proposal.md` para el motivo y `specs/simulacion-terreno/spec.md` para lo que debe cumplirse. El repositorio aún no contiene código. El equipo de desarrollo actual usa Windows con gráfica integrada, por lo que el mundo debe ser ligero.

Los datos de partida son croquis sobre vistas aéreas, con posiciones aproximadas. La escala se toma de las superficies de diseño de `docs/cortacesped/requisitos.md`: 900 m² la parcela superior y 1.000 m² la inferior, 1.900 m² en total. Son referencias para dimensionar y simular, no mediciones físicas ni la superficie segable real. Las geometrías escaladas a ellas son estimaciones de diseño. Falta medir en el terreno.

## Goals / Non-Goals

**Goals:**
- Corregir una medida en un solo sitio y volver a generar el mundo.
- Que la persona responsable reconozca su terreno en la simulación.

**Non-Goals:**
- Precisión topográfica.
- Realismo visual.
- Decidir la estrategia de simulación de motores, sensores o energía.

## Decisions

- **El mapa es la fuente y el mundo se genera.** El mundo no se edita a mano. Así el mapa podrá usarse también para las zonas del robot, sin depender de Webots (D-015).
- **Mapa en JSON independiente de Webots.** Describe el terreno, no la simulación: unidades en metros, ejes declarados, versión del formato, y elementos con identificador, parcela, tipo (contorno, zona de trabajo, obstáculo, zona prohibida, rampa o acceso), geometría (polígono, círculo o línea con anchura) y origen de la geometría (estimación de diseño o medida). La superficie de diseño de cada parcela es un dato de referencia propio, separado de la geometría. Las mediciones tomadas en el terreno se guardan aparte, con el elemento, la dimensión, el valor en metros y la fecha. Colores, alturas de representación y demás datos de Webots quedan en el generador. Así podrá reutilizarse para navegación, planificación de recorridos, obstáculos y zonas de trabajo.
- **Generador solo con la biblioteca estándar de Python**, para no instalar paquetes.
- **Formas simples:** obstáculos construidos como bloques, árboles como cilindros y zonas prohibidas como marcas planas de color.
- **Contenido inicial:**
  - Parcela inferior: invernadero, caseta, pérgola con parra, parras, frambuesas, nogal, membrillo, reguera, puerta y entrada de la rampa.
  - Parcela superior: avellano, árboles, depósitos, reguera y entrada de la rampa. El árbol de la huerta vecina no es un obstáculo, porque sus ramas están altas; su sombra se tratará más adelante.
  - Entre ambas: la rampa curva, de unos 1,5 m de ancho y pegada a la pared, como zona de paso y de corte, representada plana.
  - Una zona de trabajo inicial por parcela y otra para la rampa.
- **Privacidad:** el repositorio es público. El mapa usa coordenadas locales y formas simplificadas. No se suben coordenadas geográficas, referencias catastrales, capturas, archivos del catastro ni las coordenadas en píxeles.

## Procedimiento de elaboración del mapa

Como referencia hay dos croquis orientativos, sin foto aérea: [parcela de abajo](croquis/parcela-abajo.png) y [parcela de arriba](croquis/parcela-arriba.png). Son estimaciones de diseño, no medidas reales, y de la rampa solo marcan la entrada a cada parcela.

1. Partir de una captura por parcela, con el norte arriba. Las capturas y las anotaciones sobre ellas se guardan fuera del repositorio.
2. Marcar en cada captura los vértices del contorno, los elementos y los extremos y el recorrido de la rampa. La persona responsable confirma las marcas.
3. Calcular la escala de cada parcela para que el área de su contorno sea, como estimación inicial, la superficie de diseño: metros por píxel = raíz cuadrada de (superficie de diseño / área del contorno en píxeles).
4. Convertir a metros, con X hacia el este, Y hacia el norte y un origen local arbitrario.
5. Colocar las dos parcelas en un mismo sistema, haciendo coincidir de forma aproximada el lado que comparten, y unirlas con la rampa según el recorrido confirmado.
6. Simplificar los contornos sin que la superficie de la estimación inicial se desvíe más de un 2 % de la de diseño, y marcar estas geometrías como estimaciones de diseño.
7. Revisar el resultado superponiéndolo a las capturas, fuera del repositorio.
8. Al medir en el terreno, registrar cada medición tal como se tome y ajustar la geometría a ella. Las medidas reales prevalecen aunque el área resultante no coincida con la de diseño, que no cambia. Solo se marca como medida la geometría que quede determinada por mediciones; el resto sigue siendo estimación de diseño.

La superficie de la rampa se cuenta aparte de los 1.900 m².

El ancho de la rampa es una estimación: 1,5 m en el mapa, indicado por la persona responsable el 2026-12-29, y casi 2 m en `docs/cortacesped/requisitos.md`. No es una medición.

## Risks / Trade-offs

- [Al escalar a la superficie de diseño, los elementos también salen algo mayores que en la realidad: cerca de un 13 % en longitud en la parcela superior y un 5 % en la inferior] → Sustituirlos por sus medidas reales cuando se tomen.
- [Las estimaciones de diseño pueden confundirse con medidas reales] → Identificarlas en el mapa y en su documentación, y corregirlas al medir.
- [Webots puede ir lento con la gráfica integrada] → Sin texturas ni sombras, y con geometrías simples.
- [Un mapa simplificado sigue reflejando la forma de las parcelas] → Simplificar contornos; la persona responsable lo revisa antes de fusionar.

## Open Questions

- ¿Cuál es el recorrido de la curva de la rampa y dónde empieza y termina? Solo se conocen sus entradas aproximadas; hace falta un croquis antes de dibujarla.
- ¿Qué versión de Webots está instalada? Anotarla al generar el primer mundo.
