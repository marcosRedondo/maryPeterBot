# Requisitos del primer robot cortacésped

**Estado:** Borrador, pendiente de aprobación por la persona responsable  
**Fecha:** 2026-12-26

Este documento separa lo que ha indicado la persona responsable, las recomendaciones (no aprobadas) y lo que sigue pendiente. No fija componentes ni arquitectura.

## 1. Objetivo

Un robot cortacésped autónomo que se probará en el terreno descrito abajo y que debe poder usarse también en otros sitios.

## 2. Terreno de prueba

Las superficies catastrales se consultaron el 2026-12-26. Para el diseño y la simulación se utiliza una superficie de referencia mayor que la catastral, para no quedarse cortos. La superficie realmente segable será considerablemente menor por la caseta, el invernadero, los depósitos, los árboles y las zonas prohibidas; queda pendiente medirla. Se mantienen las superficies de diseño de 1.900 m² en total como referencia para dimensionar y simular, no como superficie segable real.

Son dos parcelas a distinta altura, unidas por una rampa en curva de casi 2 m de ancho.

| | Parcela superior | Parcela inferior |
|---|---|---|
| Superficie según catastro | 700 m² | 900 m² |
| Superficie de diseño | 900 m² | 1.000 m² |
| Cerramientos | Una pared de piedra y dos de alambre | Dos paredes de piedra y una de alambre |
| Cuarto lado | Muro de 2 m que cae a la parcela inferior | Muro de 1 m que cae a la carretera |
| Elementos | Árboles, depósitos, reguera y hierba | Caseta, invernadero, depósitos y árboles, entre otros |

- El terreno es irregular, con baches o desniveles.
- La hierba es césped descuidado, algo alto.
- La reguera mide unos 30 cm de ancho y 20 cm de profundidad.
- Hay cobertura móvil.
- No hay piscina excavada. Si se instala una, será elevada y contará como un obstáculo más.
- No hay escaleras.

## 3. Requisitos

### Funciones

- Cortar solo, sin que haya que guiarlo.
- Permitir el control manual desde el móvil (D-011).
- Avisar al móvil si hay problemas.
- Indicar las zonas de trabajo dibujándolas en un mapa.
- Cortar a una altura fija.
- Circular por la rampa y cortar en ella.

### Ritmo de trabajo

- No se fija todavía un plazo obligatorio para completar el trabajo.
- Durante la simulación se estudiará si es viable realizar el trabajo previsto en un día y se ajustará el objetivo según los resultados.
- No es necesario cortar todos los días.

### Energía

- Alimentación con batería y panel solar montado en el propio robot.
- Panel de más de 100 W.
- Cuando el nivel de batería sea bajo, detener el trabajo y permanecer parado para recargar la batería mediante el panel solar instalado en el propio robot.\n- Reanudar el trabajo cuando la batería alcance al menos el 80 % de carga.

### Entorno y uso

- El terreno se puede despejar de personas y animales mientras corta.
- Puede quedarse fuera cuando llueve, sin cortar.

## 4. Recomendaciones (no aprobadas)

- **Desniveles:** usar barrera física o un margen sin cortar junto a los muros, además de detección de desniveles. No confiar solo en el mapa.
- **Seguridad:** detener la cuchilla ante golpes, vuelcos, levantamiento u orden de emergencia, aunque el terreno se haya despejado (D-010).
- **Reguera:** marcarla como zona prohibida y, si hay que cruzarla, poner una pasarela.
- **Ancho del robot:** no superar 1 m, por la rampa en curva.
- **Recarga solar:** estudiar en la simulación y las pruebas cuánto tarda en recuperar carga parado, teniendo en cuenta la orientación del panel, las sombras y la estación del año.

## 5. A validar con la simulación y las pruebas

- **Duración del trabajo y recarga solar.** La simulación deberá estimar cuánto tarda el robot en segar la superficie de trabajo y cuánto tiempo necesita para recargar hasta el 80 % o más cuando se detenga por batería baja. Se estudiará si puede completarse el trabajo previsto en un día. Los resultados dependerán, entre otros factores, de la superficie segable real, el consumo, la potencia y orientación del panel, las sombras y la estación del año.
- Precisión de la posición necesaria para respetar las zonas del mapa, también entre árboles y muros.
- Potencia de tracción y de corte para terreno irregular, rampa y hierba alta.

## 6. Pendiente

- Medir la superficie que se corta realmente y la pendiente de la rampa.
- Confirmar si llega wifi a alguna zona.
- Potencia del panel y tamaño del robot.
- Decidir si la vuelta automática a una base puede esperar a versiones posteriores.
- Presupuesto.
