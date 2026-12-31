# Proposal

> **Propuesta aprobada** por la persona responsable el 2026-12-30. Implementada y validada el 2026-12-31.

## Why

El software del robot se probará en un simulador antes de construirlo, y para eso hace falta un terreno donde pueda moverse. Este cambio crea un primer escenario de pruebas inspirado en las parcelas disponibles y, a partir de un mapa independiente, genera un mundo de Webots (D-017).

En este primer escenario las dos parcelas se representan a la misma altura y el camino que las conecta es plano. Es una simplificación de la simulación inicial: el terreno físico tiene dos niveles unidos por una rampa, y esta decisión no descarta incorporar desniveles o pendientes en fases posteriores.

El objetivo no es reproducir exactamente las parcelas reales ni obtener una medición topográfica. Se busca un escenario suficientemente grande, reconocible y variado para estudiar la viabilidad del robot y probar situaciones representativas. El robot podrá trabajar en el futuro en terrenos muy diferentes; este primer mapa no debe condicionar su diseño ni convertirse en el único terreno admitido.

## What Changes

- Un archivo de mapa en JSON, independiente de Webots, que describe dos zonas de terreno conectadas por una rampa, con dimensiones aproximadas en metros y coordenadas locales.
- Un primer escenario basado en la imagen conjunta de los dos terrenos adjunta a la propuesta. Su geometría y proporciones se ajustarán a esa imagen y a su referencia gráfica para estimar dimensiones en metros. Esta referencia solo guía este escenario: el formato permitirá que cada terreno futuro tenga sus propias dimensiones, proporciones y escala. El escenario podrá simplificarse o ampliarse para las pruebas y no tendrá que coincidir con superficies catastrales ni superficies de diseño.
- Un generador en Python que crea el mundo de Webots a partir del mapa.
- Las dos zonas aparecen a la misma altura y se conectan mediante un camino curvo y plano que representa la rampa, con 1,5 m de anchura de diseño en este escenario. No se simula pendiente ni desnivel. La separación entre las dos parcelas no se puede cruzar salvo por el camino. Los bordes del camino se delimitan con obstáculos, sus dos entradas quedan abiertas y los obstáculos no reducen su anchura libre de 1,5 m.

El mapa describe el terreno y sus elementos, no un robot concreto. Debe poder modificarse o sustituirse por mapas de otros terrenos sin cambiar el formato por depender de la forma de estas parcelas.

Queda fuera de este cambio: el robot, el corte, la navegación, la planificación de recorridos, la pendiente de la rampa, el comportamiento del robot sobre ella, los muros como desniveles, las irregularidades del terreno, el cálculo de sombras solares, la batería, el panel solar y la aplicación móvil. Se admite una copa elevada como representación visual del árbol vecino, sin colisión en el suelo.

## Capabilities

### New Capabilities
- `simulacion-terreno`: representación de un escenario de terreno como mapa y como mundo de simulación.

### Modified Capabilities
- Ninguna.

## Impact

- Nueva carpeta `simulacion/` con el mapa, el generador, el mundo generado y sus instrucciones.
- Nueva dependencia de desarrollo: Webots y Python.
- No cambia los requisitos funcionales del cortacésped. Aclara en `docs/cortacesped/requisitos.md` que las superficies de diseño son orientativas para la simulación.
