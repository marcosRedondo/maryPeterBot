# Proposal

> **Pendiente de aprobación.** No se implementa hasta que la persona responsable apruebe la propuesta.

## Why

Cuando exista el terreno en Webots, hace falta comprobar que un robot puede moverse por él: distancias, pasos y rampa. Un robot de pruebas muy básico, conducido con el teclado, permite verlo antes de abordar la autonomía.

## What Changes

- Un robot de pruebas en Webots: una caja de unos 60 × 60 cm con dos ruedas motrices y una rueda loca.
- Control manual con las flechas del teclado.
- El robot se detiene antes de salir del terreno, chocar con un obstáculo o entrar en una zona prohibida.
- Órdenes de movimiento separadas de Webots, para poder reutilizarlas (D-015).

El robot de pruebas no decide el diseño del robot real.

Queda fuera: autonomía, planificación de recorridos, corte, batería, panel solar, sensores, aplicación móvil, pendiente de la rampa e irregularidades del terreno.

## Capabilities

### New Capabilities
- `control-manual-simulado`: conducción manual de un robot de pruebas en la simulación.

### Modified Capabilities
- Ninguna.

## Impact

- Depende del cambio `simulacion-mapa-terreno` (PR #19): se implementa cuando ese cambio esté en `master`.
- Añadirá archivos en `simulacion/`.
- No cambia los requisitos del cortacésped.
