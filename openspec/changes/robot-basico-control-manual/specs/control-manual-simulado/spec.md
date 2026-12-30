# Spec Delta

## Purpose

Permite conducir un robot de pruebas por el escenario simulado para comprobar que puede moverse por él.

## ADDED Requirements

### Requirement: Conducción con teclado
El sistema SHALL mover el robot de pruebas según las flechas del teclado.

#### Scenario: Avance, retroceso y giro
- **WHEN** se mantiene pulsada una flecha
- **THEN** el robot avanza, retrocede o gira a izquierda o derecha según la tecla

#### Scenario: Parada
- **WHEN** no hay ninguna flecha pulsada
- **THEN** el robot se detiene

### Requirement: Parada en los límites
El robot SHALL detenerse antes de que su planta salga del terreno o entre en un obstáculo o una zona prohibida del mapa.

#### Scenario: Zona prohibida
- **WHEN** se conduce el robot hacia una zona prohibida
- **THEN** se detiene antes de entrar y se informa del motivo

#### Scenario: Distancia de parada
- **WHEN** el robot se acerca a un límite con la configuración inicial
- **THEN** se detiene a unos 10 cm, y esa distancia puede cambiarse en la configuración

#### Scenario: Salir del bloqueo
- **WHEN** el robot está detenido junto a un límite y se ordena un movimiento que lo aleja
- **THEN** el robot se mueve

### Requirement: Paso por la rampa
El robot SHALL poder conducirse de una zona a otra por la rampa.

#### Scenario: Cruce en los dos sentidos
- **WHEN** se conduce el robot por la rampa
- **THEN** llega a la otra zona, en ambos sentidos, sin que las comprobaciones de límites lo bloqueen dentro de ella

### Requirement: Parámetros del robot de pruebas
El tamaño y la velocidad SHALL poder cambiarse en la configuración sin modificar el código.

#### Scenario: Otro tamaño
- **WHEN** se cambian el ancho o el largo y se vuelve a ejecutar la simulación
- **THEN** el robot y la comprobación de límites usan el nuevo tamaño

### Requirement: Órdenes independientes del simulador
Las órdenes de movimiento y la comprobación de límites SHALL funcionar sin Webots.

#### Scenario: Pruebas sin simulador
- **WHEN** se ejecutan las pruebas en un equipo sin Webots
- **THEN** se comprueban las órdenes y los límites
