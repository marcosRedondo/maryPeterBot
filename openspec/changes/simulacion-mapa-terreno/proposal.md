# Proposal

> **Pendiente de nueva aprobación.** La propuesta se aprobó el 2026-12-29 y se ha cambiado después. No se implementa hasta que la persona responsable apruebe esta versión.

## Why

El software del robot se probará en un simulador antes de construirlo, y para eso hace falta un terreno donde pueda moverse. Este cambio crea un primer escenario de pruebas inspirado en las parcelas disponibles y, a partir de un mapa independiente, genera un mundo de Webots (D-017).

El objetivo no es reproducir exactamente las parcelas reales ni obtener una medición topográfica. Se busca un escenario suficientemente grande, reconocible y variado para estudiar la viabilidad del robot y probar situaciones representativas. El robot podrá trabajar en el futuro en terrenos muy diferentes; este primer mapa no debe condicionar su diseño ni convertirse en el único terreno admitido.

## What Changes

- Un archivo de mapa en JSON, independiente de Webots, que describe dos zonas de terreno conectadas por una rampa, con dimensiones aproximadas en metros y coordenadas locales.
- Un primer escenario basado en los croquis disponibles, simplificado y ampliado cuando resulte útil para las pruebas. Las dimensiones y proporciones serán coherentes entre sí, pero no tendrán que coincidir con las superficies catastrales ni con las superficies de diseño. La escala la fija la zona baja, de unos 1.000 m² orientativos; la zona alta usa la misma escala y queda en unos 810 m².
- Un generador en Python que crea el mundo de Webots a partir del mapa.
- Las dos zonas aparecen planas y unidas por la rampa curva, también plana, con obstáculos y zonas diferenciados.

El mapa describe el terreno y sus elementos, no un robot concreto. Debe poder modificarse o sustituirse por mapas de otros terrenos sin cambiar el formato por depender de la forma de estas parcelas.

Queda fuera de este cambio: el robot, el corte, la navegación, la planificación de recorridos, la pendiente de la rampa, el comportamiento del robot sobre ella, los muros como desniveles, las irregularidades del terreno, las sombras, la batería, el panel solar y la aplicación móvil.

## Capabilities

### New Capabilities
- `simulacion-terreno`: representación de un escenario de terreno como mapa y como mundo de simulación.

### Modified Capabilities
- Ninguna.

## Impact

- Nueva carpeta `simulacion/` con el mapa, el generador, el mundo generado y sus instrucciones.
- Nueva dependencia de desarrollo: Webots y Python.
- No cambia los requisitos funcionales del cortacésped. Aclara en `docs/cortacesped/requisitos.md` que las superficies de diseño son orientativas para la simulación.
