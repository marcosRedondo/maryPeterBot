# Proposal

> **Propuesta aprobada** por la persona responsable el 2026-12-29. Pendiente de implementar.

## Why

El software del robot se probará en un simulador antes de construirlo, y para eso hace falta primero un terreno donde pueda moverse. Este cambio crea un mapa del terreno de prueba y, a partir de él, un mundo de Webots (D-017).

## What Changes

- Un archivo de mapa en JSON, independiente de Webots, con las dos parcelas y la rampa en metros y coordenadas locales: contornos, zonas de trabajo, obstáculos y zonas prohibidas.
- Un procedimiento para elaborar el mapa a partir de referencias visuales, con las superficies de diseño de los requisitos (900 m² la parcela superior y 1.000 m² la inferior).
- Un generador en Python que crea el mundo de Webots a partir del mapa.
- Las dos parcelas aparecen planas, en su posición relativa y unidas por la rampa curva, también plana.

Queda fuera de este cambio: el robot, el corte, la navegación, la planificación de recorridos, la pendiente de la rampa, el comportamiento del robot sobre ella, los muros como desniveles, las irregularidades del terreno, las sombras, la batería, el panel solar y la aplicación móvil.

## Capabilities

### New Capabilities
- `simulacion-terreno`: representación del terreno de prueba como mapa y como mundo de simulación.

### Modified Capabilities
- Ninguna.

## Impact

- Nueva carpeta `simulacion/` con el mapa, el generador, el mundo generado y sus instrucciones.
- Nueva dependencia de desarrollo: Webots y Python.
- No cambia los requisitos del cortacésped.
