# Tasks

## 1. Preparación

- [ ] 1.1 Revisar la compatibilidad con el formato v1 de `simulacion/mapa.json`, ya integrado en `master` mediante `simulacion-mapa-terreno`.

## 2. Lógica

- [ ] 2.1 Órdenes de movimiento y parámetros del robot, sin depender de Webots.
- [ ] 2.2 Comprobar la planta completa del robot frente a los límites, obstáculos y zonas prohibidas del mapa, incluido el margen configurable durante los giros.
- [ ] 2.3 Probar las órdenes y los límites de 2.1 y 2.2, incluidos los obstáculos, la salida del terreno, los giros junto a límites, la salida de un bloqueo y el paso por la rampa en ambos sentidos.

## 3. Webots

- [ ] 3.1 Robot de pruebas con dos ruedas motrices y una rueda loca.
- [ ] 3.2 Controlador que lee el teclado y aplica las órdenes.

## 4. Validación

- [ ] 4.1 La persona responsable conduce el robot por las dos zonas y la rampa, comprueba la parada a unos 10 cm de los límites con la configuración inicial y verifica que puede salir de un bloqueo.

## 5. Cierre

- [ ] 5.1 Archivar el cambio en la rama antes de fusionar (D-018).
