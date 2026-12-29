# Tasks

## 1. Mapa

- [ ] 1.1 Definir el formato JSON, independiente de Webots, y documentarlo en `simulacion/README.md`.
- [ ] 1.2 Confirmar con un croquis el recorrido, el inicio y el final de la rampa.
- [ ] 1.3 Elaborar el mapa de las dos parcelas y la rampa con el procedimiento de `design.md`, escalado inicialmente a 900 y 1.000 m² y con esas geometrías identificadas como estimaciones de diseño.

## 2. Generador

- [ ] 2.1 Crear el generador en Python, con validación de los datos obligatorios.
- [ ] 2.2 Añadir pruebas del generador: mapa válido, superficies de la estimación inicial, medida real que no coincide con el diseño, conexión de la rampa, cambio de una medida y mapa no válido.

## 3. Validación

- [ ] 3.1 Abrir el mundo en Webots, anotar la versión usada y comprobar que carga sin errores y con fluidez suficiente.
- [ ] 3.2 La persona responsable revisa que reconoce el terreno y que no se publica ningún dato de localización.
- [ ] 3.3 Medir al menos un lado de cada parcela y el invernadero, y registrar las medidas reales tal como se tomen y corregir la geometría afectada. No alterar ninguna medida para que coincida con las superficies de diseño, que se mantienen como referencia aparte.

## 4. Cierre

- [ ] 4.1 Archivar el cambio en la rama antes de fusionar (D-018).
