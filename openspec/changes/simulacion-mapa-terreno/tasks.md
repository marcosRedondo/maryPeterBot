# Tasks

## 1. Mapa

- [ ] 1.1 Definir el formato JSON, independiente de Webots y del robot, y documentarlo en `simulacion/README.md`.
- [x] 1.2 Confirmar con un croquis el recorrido, el inicio y el final de la rampa.
- [ ] 1.3 Elaborar el mapa inicial de las dos zonas y el camino de conexión con dimensiones aproximadas en metros, ajustando la geometría y las proporciones a `croquis/conjunto.png` y a su referencia gráfica. Esta escala solo corresponde al escenario inicial; el formato permitirá mapas futuros con dimensiones y escalas propias. Identificar como estimaciones las geometrías que no procedan de medidas. El camino será plano, tendrá 1,5 m de anchura de diseño y conectará ambas zonas.

## 2. Generador

- [ ] 2.1 Crear el generador en Python, con validación de los datos obligatorios.
- [ ] 2.2 Añadir pruebas del generador: mapa válido, unidades, rectángulos/cuadrados, círculos, líneas/segmentos, polígonos sencillos, continuidad y anchura de 1,5 m del camino, obstáculos que delimitan ambos bordes, zonas exteriores no transitables/prohibidas, cambio de una dimensión, mapa no válido y lectura independiente de Webots.

## 3. Validación

- [ ] 3.1 Abrir el mundo en Webots, anotar la versión usada y comprobar que carga sin errores y con fluidez suficiente.
- [ ] 3.2 La persona responsable revisa que el escenario resulta reconocible y útil para las pruebas, que las dimensiones mantienen una escala coherente, que el camino plano tiene 1,5 m de anchura de diseño, que sus bordes están delimitados por obstáculos y que las zonas exteriores están marcadas como no transitables/prohibidas y que no se publica ningún dato de localización.
- [ ] 3.3 (Opcional, posterior) Incorporar medidas reales de elementos del terreno si aportan valor para mejorar el escenario. No son necesarias para validar ni completar la primera simulación. Si se miden lados de las parcelas o el invernadero, conservar las medidas reales tal como se tomen, aunque no coincidan con las superficies de diseño; no alterarlas para forzar los 1.900 m² de referencia.

## 4. Cierre

- [ ] 4.1 Archivar el cambio en la rama antes de fusionar (D-018).
