# Design

## Context

Ver `proposal.md` para el motivo y `specs/control-manual-simulado/spec.md` para lo que debe cumplirse. El mapa y el mundo de Webots los crea el cambio `simulacion-mapa-terreno`, todavía sin implementar.

## Goals / Non-Goals

**Goals:**
- Ver el robot moverse por todo el escenario, incluida la rampa.
- Poder cambiar tamaño y velocidad sin rehacer el código.

**Non-Goals:**
- Simular motores, tracción o consumo de forma realista.
- Imitar cómo conocerá su posición el robot físico.

## Decisions

- **Robot mínimo:** caja de 60 × 60 cm, dos ruedas motrices y una rueda loca. Gira variando la velocidad de cada lado. Es menor que el máximo de 1 m de los requisitos.
- **Parámetros de prueba:** ancho, largo, separación de ruedas y velocidad se leen de un archivo de configuración. Velocidad inicial: 0,5 m/s, ajustable.
- **Control:** flecha arriba avanza, abajo retrocede, izquierda y derecha giran sobre el sitio. Sin tecla pulsada, el robot para.
- **Lógica separada de Webots:** las órdenes de movimiento y la comprobación de límites son código Python que no depende de Webots. Un adaptador lee el teclado y mueve las ruedas.
- **Límites a partir del mapa:** se usa la posición y orientación que da el simulador y se compara la planta del robot, con un margen configurable (10 cm al principio), con el mapa. Es una simplificación de la simulación: el robot físico necesitará otra forma de localizarse.
- **Salir de un bloqueo:** se impide solo el movimiento que empeora la situación; el robot puede retroceder o girar hacia zona libre.

## Risks / Trade-offs

- [El formato del mapa puede cambiar al implementarlo] → Revisar este cambio antes de programar.
- [La posición exacta oculta problemas de localización] → Se tratará en un cambio posterior.
- [La rampa plana no prueba tracción] → Fuera del alcance.

## Open Questions

- Ninguna que impida aprobar la propuesta.
