# Tasks

## 1. Mapa

- [x] 1.1 Definir el formato JSON, independiente de Webots y del robot, y documentarlo en `simulacion/README.md`.
- [x] 1.2 Confirmar con un croquis el recorrido, el inicio y el final de la rampa.
- [x] 1.3 Elaborar el mapa inicial de las dos zonas y el camino de conexión con dimensiones aproximadas en metros, ajustando la geometría y las proporciones a `croquis/conjunto.png` y a su referencia gráfica. Esta escala solo corresponde al escenario inicial; el formato permitirá mapas futuros con dimensiones y escalas propias. Identificar como estimaciones las geometrías que no procedan de medidas. El camino será plano, tendrá 1,5 m de anchura de diseño y conectará ambas zonas.

## 2. Generador

- [x] 2.1 Crear el generador en Python, con validación de los datos obligatorios.
- [x] 2.2 Añadir pruebas del generador: mapa válido, unidades, rectángulos/cuadrados, círculos, líneas/segmentos, polígonos sencillos, continuidad y anchura de 1,5 m del camino, obstáculos en los bordes, entradas abiertas, separación entre parcelas cruzable solo por el camino, cambio de una dimensión, mapa no válido y lectura independiente de Webots.

## 3. Validación

- [x] 3.1 Abrir el mundo en Webots, anotar la versión usada y comprobar que carga sin errores y con fluidez suficiente. Verificado en R2027a, con la simulación y la cámara en funcionamiento y sin errores visibles en la consola.
- [x] 3.2 La persona responsable revisa que el escenario resulta reconocible y útil para las pruebas, que las dimensiones mantienen una escala coherente, que el camino plano tiene 1,5 m de anchura de diseño, que sus bordes están delimitados por obstáculos, que solo por él se cruza de una parcela a otra y que no se publica ningún dato de localización. La persona responsable dio por válido el mapa.
- [ ] 3.3 (Opcional, posterior) Incorporar medidas reales de elementos del terreno si aportan valor para mejorar el escenario. No son necesarias para validar ni completar la primera simulación. Si se miden lados de las parcelas o el invernadero, conservar las medidas reales tal como se tomen, aunque no coincidan con las superficies de diseño; no alterarlas para forzar los 1.900 m² de referencia.

## 4. Cierre

- [x] 4.1 Archivar el cambio en la rama antes de fusionar (D-018).
