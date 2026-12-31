# Escenario de terreno

El mapa `mapa.json` describe un escenario plano en coordenadas locales. El mundo
`mundos/terreno.wbt` se genera a partir del mapa y no se edita a mano. No incluye
un robot. Las dos parcelas están a la misma altura en esta primera simulación.
El terreno físico tiene dos niveles y una rampa. La pendiente queda para una
fase posterior.

## Formato del mapa

La versión 1 es JSON legible sin Webots ni dependencias de Python adicionales.

- `version` vale 1, `unidades` vale `m` y `ejes` contiene `["x", "y"]`.
  Cada escenario define sus propias dimensiones y escala métrica.
- `zonas` contiene el identificador, nombre, origen y contorno de cada parcela.
  `superficie_diseno_m2`, cuando existe, es una referencia independiente de la
  geometría. No determina el área del contorno ni la superficie segable.
- `elementos` contiene identificador, zona, nombre, tipo, origen y geometría.
  Los tipos son `trabajo`, `transitable`, `obstaculo`, `prohibida`, `acceso`,
  `conexion` y `sombra`. Una zona puede ser el identificador de una parcela o `conexion`
  para elementos compartidos.
- Una `sombra` define `altura_base` y `altura` en metros. Su volumen elevado
  se representa sin colisión en Webots, como las ramas del árbol vecino.
- `origen` indica `estimacion` o `medida`. Las mediciones reales se registran
  por separado en `mediciones`, con `elemento`, `dimension`, `valor` en metros
  y `fecha`. Se conserva el valor medido aunque difiera de la superficie de
  diseño.
- Una geometría `rectangulo` usa `origen` como esquina inferior izquierda y
  `tamano` como ancho y largo. Un cuadrado tiene ambos lados iguales. Los
  rectángulos girados se pueden describir mediante sus cuatro vértices como polígono.
- Un `circulo` usa `centro` y `radio`. Un `poligono` usa una lista de `puntos`
  que no repite el primero al final.
- Una `linea` usa `puntos` consecutivos y `ancho` como anchura total. Una
  conexión añade `espesor_bordes`, situado fuera de la anchura libre. Sus
  extremos quedan abiertos.
- Un obstáculo lineal puede indicar `paso` con el identificador de una
  conexión. El generador abre en ese obstáculo el espacio ocupado por la
  conexión y sus bordes.

El escenario inicial se inspira en el croquis conjunto de OpenSpec y su barra
de 10 m. Sus dimensiones son estimaciones de diseño y pueden simplificarse
para las pruebas. Los 900 y 1.000 m² de diseño de las parcelas son referencias
orientativas. La anchura libre de diseño del camino es de 1,5 m. No se incluyen
coordenadas geográficas, referencias catastrales ni imágenes aéreas privadas.

## Generación y pruebas

Desde la raíz del repositorio, con Python 3.10 o posterior

```text
python simulacion/generar_mundo.py
python -m unittest discover -s simulacion -v
```

`vista.json` conserva la posición y orientación inicial de la cámara del
escenario. `posicion` usa metros, `orientacion` contiene el eje y el ángulo en
radianes y `campo_vision` se expresa en radianes. La vista se mantiene separada
de la geometría del terreno.

Para usar otro mapa o destino

```text
python simulacion/generar_mundo.py --mapa ruta/al/mapa.json --salida ruta/mundo.wbt
```

Se puede indicar una vista con `--vista ruta/a/vista.json`. Al usar otro mapa
sin esa opción, el generador calcula una vista inicial.

El generador valida los datos antes de sustituir el mundo. Si el mapa no es
válido, conserva el archivo anterior. El mundo usa superficies planas,
obstáculos estáticos y colores para distinguir tipos de zona. Las alturas y
colores de representación pertenecen al generador.

Para revisar el resultado, abre `mundos/terreno.wbt` en Webots. Comprueba la
carga, la fluidez, el recorrido del camino y sus entradas abiertas. La persona
responsable debe revisar también la distribución y la utilidad del escenario
antes de archivar el cambio OpenSpec.

## Estado de la comprobación

Las pruebas automáticas de Python verifican el mapa y la generación del mundo.
Webots R2027a cargó y mostró el mundo sin errores visibles en la consola.
Se comprobó el avance de la simulación y la respuesta de la cámara. La persona
responsable validó el mapa el 2026-12-31. Las mediciones reales quedan para una
fase posterior.
