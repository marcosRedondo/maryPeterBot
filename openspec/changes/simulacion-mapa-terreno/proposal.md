# Proposal

## Why

El software del robot se probará en un simulador antes de construirlo, y para eso hace falta primero un terreno donde pueda moverse. Este cambio crea un mapa del terreno de prueba y, a partir de él, un mundo de Webots (D-017).

## What Changes

- Un archivo de mapa con las dos parcelas en metros y coordenadas locales: contorno, obstáculos y zonas prohibidas.
- Un generador en Python que crea el mundo de Webots a partir del mapa.
- Las dos parcelas aparecen planas y separadas.

Queda fuera de este cambio: el robot, el corte, la rampa, los muros como desniveles, las irregularidades del terreno, las sombras, la batería, el panel solar y la aplicación móvil.

## Capabilities

### New Capabilities
- `simulacion-terreno`: representación del terreno de prueba como mapa y como mundo de simulación.

### Modified Capabilities
- Ninguna.

## Impact

- Nueva carpeta `simulacion/` con el mapa, el generador, el mundo generado y sus instrucciones.
- Nueva dependencia de desarrollo: Webots y Python.
- No cambia los requisitos del cortacésped.
