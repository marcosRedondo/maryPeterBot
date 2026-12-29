# Design

## Context

Ver `proposal.md` para el motivo y `specs/simulacion-terreno/spec.md` para lo que debe cumplirse. El repositorio aún no contiene código. El equipo de desarrollo actual usa Windows con gráfica integrada, por lo que el mundo debe ser ligero.

Los datos de partida son croquis sobre vistas aéreas, con posiciones aproximadas y escala estimada a partir de las superficies catastrales (700 m² la parcela superior y 900 m² la inferior). Falta medir en el terreno.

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
- **Mapa en JSON** y generador solo con la biblioteca estándar de Python, para no instalar paquetes.
- **Formas simples:** obstáculos construidos como bloques, árboles como cilindros y zonas prohibidas como marcas planas de color.
- **Contenido inicial:**
  - Parcela inferior: invernadero, caseta, pérgola con parra, parras, frambuesas, nogal, membrillo, reguera, puerta y entrada de la rampa.
  - Parcela superior: avellano, árboles, depósitos, reguera y entrada de la rampa. El árbol de la huerta vecina no es un obstáculo, porque sus ramas están altas; su sombra se tratará más adelante.
- **Privacidad:** el repositorio es público. El mapa usa coordenadas locales con origen en una esquina y formas simplificadas. No se suben coordenadas geográficas, referencias catastrales, capturas ni archivos del catastro.

## Risks / Trade-offs

- [Las medidas son estimaciones] → Marcarlas como provisionales en el mapa y corregirlas al medir.
- [Webots puede ir lento con la gráfica integrada] → Sin texturas ni sombras, y con geometrías simples.
- [Un mapa simplificado sigue reflejando la forma de las parcelas] → Simplificar contornos; la persona responsable lo revisa antes de fusionar.

## Open Questions

- ¿Qué versión de Webots está instalada? Anotarla al generar el primer mundo.
