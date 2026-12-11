# Soluciones a los riesgos de segmentación

<!-- audio:inicio soluciones-segmentacion -->
<div class="audio" data-slug="soluciones-segmentacion"><p class="audio__cab"><strong>Escuchar esta ficha</strong><span class="audio__dur">19:29</span></p><audio class="audio__el" controls preload="none" src="/final-arquitectura-de-computadoras/audio/soluciones-segmentacion.mp3"></audio><script type="application/json" class="audio__datos">{"slug": "soluciones-segmentacion", "capitulos": [{"t": 0.0, "titulo": "Soluciones a los riesgos de segmentación"}, {"t": 3.12, "titulo": "Definición"}, {"t": 67.5, "titulo": "Desarrollo"}, {"t": 750.99, "titulo": "Diagrama"}, {"t": 933.23, "titulo": "Ventajas y desventajas o comparaciones"}, {"t": 954.1, "titulo": "Ejemplo del curso"}, {"t": 1137.91, "titulo": "Repaso de este tema"}, {"t": 1143.29, "titulo": "Preguntas de final sobre este tema"}, {"t": 1150.17, "titulo": "Fuentes citadas"}], "anexo": [{"id": "ac-tabla-1", "tipo": "tabla", "cols": ["#", "Estrategia", "Ejemplo"]}, {"id": "ac-tabla-2", "tipo": "tabla", "cols": ["Por hardware", "Por software"]}, {"id": "ac-listado-1", "tipo": "listado", "texto": "LW  R1, 100(R2)"}, {"id": "ac-listado-2", "tipo": "listado", "texto": "LW R1, 100(R2)    F  D  X  M  W"}, {"id": "ac-tabla-3", "tipo": "tabla", "cols": ["Caso", "Secuencia", "Adelantamiento requerido"]}, {"id": "ac-formula-1", "tipo": "formula", "texto": "entonces PC = PC + desplazamiento"}, {"id": "ac-tabla-4", "tipo": "tabla", "cols": ["Ventajas", "Desventajas"]}, {"id": "ac-tabla-5", "tipo": "tabla", "cols": ["Caso", "Origen de la instrucción", "Comentario"]}, {"id": "ac-tabla-6", "tipo": "tabla", "cols": ["Ciclos de parada", "Adelantamiento (forwarding)"]}, {"id": "ac-tabla-7", "tipo": "tabla", "cols": ["Por hardware", "Por software"]}, {"id": "ac-tabla-8", "tipo": "tabla", "cols": ["Estática", "Dinámica"]}, {"id": "ac-tabla-9", "tipo": "tabla", "cols": ["Caso 1 — antes del salto", "Caso 2 — destino del salto", "Caso 3 — a continuación del salto"]}, {"id": "ac-tabla-10", "tipo": "tabla", "cols": ["Etapa", "Nombre"]}, {"id": "ac-tabla-11", "tipo": "tabla", "cols": ["Caso", "Situación", "Penalización"]}, {"id": "ac-listado-3", "tipo": "listado", "texto": "ADD.D F1, F2, F3"}, {"id": "ac-tabla-12", "tipo": "tabla", "cols": ["Unidad de punto flotante", "Etapas"]}]}</script><details class="audio__anexo"><summary><strong>Anexo</strong> <span>lo que el audio no puede leer (16 cosas)</span></summary><ol class="audio__lista"><li><a class="audio__nx" href="#ac-tabla-1">Tabla 1</a><span class="audio__que"># · Estrategia · Ejemplo</span><span class="audio__donde">1. Solución a los conflictos estructurales</span></li><li><a class="audio__nx" href="#ac-tabla-2">Tabla 2</a><span class="audio__que">Por hardware · Por software</span><span class="audio__donde">2. Soluciones a los conflictos por dependencia de datos</span></li><li><a class="audio__nx" href="#ac-listado-1">Listado 1</a><span class="audio__que">2 líneas de código</span><span class="audio__donde">2.a — Ciclos de parada (hardware)</span></li><li><a class="audio__nx" href="#ac-listado-2">Listado 2</a><span class="audio__que">2 líneas de código</span><span class="audio__donde">2.b — Adelantamiento o forwarding (hardware)</span></li><li><a class="audio__nx" href="#ac-tabla-3">Tabla 3</a><span class="audio__que">Caso · Secuencia · Adelantamiento requerido</span><span class="audio__donde">2.b — Adelantamiento o forwarding (hardware)</span></li><li><a class="audio__nx" href="#ac-formula-1">Fórmula 1</a><span class="audio__que"><code>entonces PC = PC + desplazamiento</code></span><span class="audio__donde">3.b — Adelantar la resolución del salto a la etapa D</span></li><li><a class="audio__nx" href="#ac-tabla-4">Tabla 4</a><span class="audio__que">Ventajas · Desventajas</span><span class="audio__donde">Predicción de saltos por hardware</span></li><li><a class="audio__nx" href="#ac-tabla-5">Tabla 5</a><span class="audio__que">Caso · Origen de la instrucción · Comentario</span><span class="audio__donde">Resolución de saltos por software — el delay slot</span></li><li><a class="audio__nx" href="#ac-tabla-6">Tabla 6</a><span class="audio__que">Ciclos de parada · Adelantamiento (forwarding)</span><span class="audio__donde">Ciclos de parada vs. forwarding</span></li><li><a class="audio__nx" href="#ac-tabla-7">Tabla 7</a><span class="audio__que">Por hardware · Por software</span><span class="audio__donde">Soluciones por hardware vs. por software</span></li><li><a class="audio__nx" href="#ac-tabla-8">Tabla 8</a><span class="audio__que">Estática · Dinámica</span><span class="audio__donde">Predicción estática vs. dinámica</span></li><li><a class="audio__nx" href="#ac-tabla-9">Tabla 9</a><span class="audio__que">Caso 1 — antes del salto · Caso 2 — destino del salto · Caso 3 — a continuación del salto</span><span class="audio__donde">Los 3 casos de relleno del delay slot</span></li><li><a class="audio__nx" href="#ac-tabla-10">Tabla 10</a><span class="audio__que">Etapa · Nombre</span><span class="audio__donde">Segmentación en el i80486</span></li><li><a class="audio__nx" href="#ac-tabla-11">Tabla 11</a><span class="audio__que">Caso · Situación · Penalización</span><span class="audio__donde">Segmentación en el i80486</span></li><li><a class="audio__nx" href="#ac-listado-3">Listado 3</a><span class="audio__que">2 líneas de código</span><span class="audio__donde">nanoMIPS multifuncional — punto flotante</span></li><li><a class="audio__nx" href="#ac-tabla-12">Tabla 12</a><span class="audio__que">Unidad de punto flotante · Etapas</span><span class="audio__donde">nanoMIPS multifuncional — punto flotante</span></li></ol></details></div>
<!-- audio:fin soluciones-segmentacion -->

## Definición

Los **riesgos** de la segmentación —estructurales, por dependencia de datos y por
dependencia de control— **pueden producir atascos en el flujo de las
instrucciones**. Esta ficha reúne las **técnicas que permiten reducir y, en
algunos casos, eliminar los efectos de los riesgos**.

**La solución más elemental** para superar los atascos producto de los 3 tipos de
riesgos es **agregar puntos de parada en el cauce hasta que el conflicto
desaparezca**. El gran problema de este tipo de solución es que **el rendimiento
cae fuertemente por la cantidad de tiempos muertos que se insertan**; inclusive
**puede llegar a ser hasta inútil aplicar la segmentación**.

Los tres riesgos, tal como los recapitula la clase 5:

- **Estructurales:** provocados por conflictos en el uso de los "recursos". Los
  recursos típicamente son memoria, ALU, registros.
- **Por dependencia de datos:** conflictos originados entre 2 o más instrucciones
  que **comparten un mismo dato**. Por ejemplo, una instrucción produce un
  resultado que lo necesita otra, ambas dentro del cauce de datos.
- **Por dependencia de control:** ejecución de instrucciones que **alteran la
  secuencia normal de ejecución**, es decir, **instrucciones de salto**
  (condicional e incondicional).

[Ver la ficha de segmentación de cauce](segmentacion.md).

<p class="fuentes">Fuente: <code>Teorías/05 Arq clase5 Algunas soluciones.pdf</code>, fil. 4–5.</p>

## Desarrollo

### 1. Solución a los conflictos estructurales

**La solución a estos conflictos consiste básicamente en "agregar más
hardware".** Estrategias usadas:

| # | Estrategia | Ejemplo |
|---|---|---|
| **1** | **Duplicación de recursos de hardware** | Agregar sumadores o restadores **además de la ALU** |
| **2** | **Separación del recurso en conflicto** | **Separar memorias de instrucciones y datos** (MI y MD) |
| **3** | **Subdividir el acceso al recurso** | En el acceso al **banco de registros**: la **escritura** de un registro se hace en el **primer semiciclo** de reloj y la **lectura en el segundo semiciclo**, con lo que en un ciclo se pueden hacer las 2 operaciones —**siempre y cuando la velocidad del recurso lo soporte**— |

<!-- practica:inicio INL-SOL-01 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-SOL-01"></div>
<script type="application/json" id="in-INL-SOL-01">{"items":[{"id":"INL-SOL-01","tema":"soluciones-segmentacion","tema_nombre":"Soluciones a los riesgos de segmentación","consigna":"Las 3 estrategias contra conflictos estructurales tienen algo en común. ¿Qué?","opciones":[{"texto":"Todas consisten en agregar hardware o repartir mejor el existente.","explicacion":"Correcto: duplicar recursos, separar el recurso en conflicto, o subdividir su acceso."},{"texto":"Todas las resuelve el compilador.","explicacion":"Las soluciones por compilador son para dependencias de datos y de control."},{"texto":"Todas requieren predecir el comportamiento del programa.","explicacion":"La predicción es para los saltos, o sea los conflictos de control."}],"correctas":[0],"fuente":"Teorías/05 Arq clase5 Algunas soluciones.pdf, fil. 7–11."}],"temas":[]}</script>
<!-- practica:fin INL-SOL-01 -->

### 2. Soluciones a los conflictos por dependencia de datos

Recordar los 3 tipos de dependencias: **RAW** (lectura después de escritura,
dependencia real), **WAR** (escritura después de lectura, antidependencia) y
**WAW** (escritura después de escritura, dependencia de salida).

**Las soluciones se pueden implementar de 2 maneras:**

| | **Por hardware** | **Por software** |
|---|---|---|
| Técnica 1 | **Retardos** en las etapas del cauce (ciclos de parada) | **Introducción de NOP** — equivalente a insertar retardos / puntos de parada |
| Técnica 2 | **Adelantamiento de operandos (*forwarding*)** entre etapas del cauce | **Reordenación de código** |

#### 2.a — Ciclos de parada (hardware)

La solución más sencilla es **agregar retardos o ciclos de parada en la ruta de
datos**.

**Ejemplo del curso.** Hay una dependencia **RAW con el registro R1** entre:

```
LW  R1, 100(R2)
ADD R3, R1, R4
```

- La instrucción **ADD requiere, en la etapa D (decodificación), el valor de R1**,
  que se carga en la instrucción previa **LW en la etapa W** (escritura en el
  banco de registros).
- **La etapa D de ADD no se puede ejecutar hasta que se ejecute la etapa W de LW.**
- Si se considera que **R1 se escribe en el primer medio ciclo de la etapa W** y
  **se lee en el segundo semiciclo de la etapa D**, entonces **agregando 2 ciclos
  de parada se resuelve el conflicto**.

**El gran problema:** los ciclos de parada agregados **reducen fuertemente la
performance** del procesador segmentado.

#### 2.b — Adelantamiento o *forwarding* (hardware)

**Este método consiste en pasar directamente ("adelantar"), desde una unidad
funcional a otra, el resultado obtenido en una instrucción a las instrucciones
siguientes que lo necesitan como operando.**

Si el dato que necesita la instrucción **i+1** ya está calculado por la
instrucción **i**, se puede **llevar (adelantar) a la entrada de la etapa de la
instrucción i+1 que lo necesita, sin esperar la etapa final de escritura de la
instrucción i**.

Esta solución **puede ser relativamente sencilla de implementar si se identifican
todos los adelantamientos** y se pueden adelantar los datos a las unidades que lo
necesitan.

**Ejemplo del curso — LW seguido de SW.** Hay dependencia RAW entre la escritura
de R1 en `LW R1, 100(R2)` y su lectura en `SW R1, 0(R10)`:

```
LW R1, 100(R2)    F  D  X  M  W
SW R1, 0(R10)        F  D  X  M  W
```

- **No se puede ejecutar el ciclo M de SW hasta que se resuelva el ciclo W de LW.**
- Pero **el dato que se va a cargar en R1 ya está disponible en la etapa previa
  (M) de la instrucción LW**, aunque aún no se haya cargado en R1 (etapa W).
- **Si hubiera un camino que adelantara el dato desde la salida de la unidad M
  hasta la entrada de la misma unidad**, no habría que esperar el ciclo W de LW
  para ejecutar el ciclo M de SW.

**Los 8 casos de conflicto RAW del nanoMIPS.** En procesadores sencillos como el
nanoMIPS este análisis es relativamente fácil; **si el procesador es más complejo
el análisis puede resultar muy complicado**. En el nanoMIPS se identifican **8
tipos de conflictos por dependencia de datos (del tipo RAW únicamente)**:

| Caso | Secuencia | Adelantamiento requerido |
|---|---|---|
| **1** | LW seguido de SW | Salida de **M** → entrada de **M** |
| **2** | LW seguido de aritmética-lógica | Salida de **M** → entrada de **X** |
| **3** | LW seguido de BEQ | Salida de **M** → entrada de **X** |
| **4** | Aritmético-lógica seguida de SW | Salida de **M** → entrada de **M** |
| **5** | Aritmético-lógica seguida de aritmético-lógica | Salida de **X** → entrada de **X** |
| **6** | Aritmético-lógica seguida de BEQ | Salida de **X** → entrada de **X** |
| **7** | LW seguido de LW | Salida de **M** → entrada de **X** |
| **8** | Aritmético-lógica seguida de LW | Salida de **X** → entrada de **X** |

**Los 8 casos se agrupan en 3 problemas de adelantamiento:**

1. **Casos 1 y 4:** adelantamiento desde la **salida de M a la entrada de M**.
2. **Casos 2, 3 y 7:** adelantamiento desde la **salida de M a la entrada de X**.
3. **Casos 5, 6 y 8:** adelantamiento desde la **salida de X a la entrada de X**.

**Cómo se implementa.** Se resuelve **usando multiplexores (MUX)**:

- Para los grupos 1 y 2 (casos 1, 2, 3, 4 y 7): la **trayectoria de los datos
  desde M hasta el banco de registros (BR) tiene una derivación que termina en
  multiplexores**, que permiten **seleccionar distintas alternativas de fuentes de
  datos a X (ALU) y a M (memoria de datos)**.
- Para el grupo 3 (casos 5, 6 y 8): la **trayectoria desde X hasta M o el BR tiene
  una derivación que termina en los mismos multiplexores**.

**Cuando una unidad auxiliar, identificada como *unidad de adelantamiento*,
detecta en los campos de las instrucciones que se están ejecutando las
dependencias, selecciona en los MUX asociados a ella las entradas necesarias para
adelantar los datos requeridos** (por X o por M).

!!! success "Conclusión de la teoría sobre el forwarding"
    *Existen soluciones a los conflictos por dependencia de datos que permiten
    reducir o eliminar el impacto de estos conflictos en la performance del
    procesador. **Los cambios introducidos no son complicados de implementar, y
    sus resultados justifican ampliamente su uso.***

#### 2.c — Soluciones por software

Otra técnica para evitar los atascos por dependencia de datos es **a través del
software**. Esta solución **es realizada por el compilador**, por lo que —al igual
que las técnicas por hardware— **es "transparente" al programador**. Hay 2
posibles soluciones:

- **Introducción de instrucciones NOP** (es decir, retardos) entre las
  instrucciones que tienen dependencia de datos. **Genera retardos que reducen la
  performance** del procesador; es equivalente al uso de puntos de parada.
- **Reordenamiento de instrucciones**, para tratar de **aumentar la separación
  entre las instrucciones con dependencia de datos**. Hay que tener **cuidado con
  modificar el comportamiento del programa**.

**Ejemplo del curso — reordenamiento.** Sobre un programa original de **9
instrucciones**:

- Hay dependencias **entre las instrucciones 2 y 3 (registro R3)** y **entre la 3
  y la 4 (registro R6)**.
- **La instrucción 4 no se puede reubicar** porque tiene dependencia con la 3,
  **pero la instrucción 5 no depende de ninguna de las anteriores**.
- Entonces, **reubicando la instrucción 5 a continuación de la 2, se elimina la
  dependencia sin alterar la lógica del programa**.

El compilador continúa con este proceso intentando reordenar las instrucciones
para evitar los conflictos. **En caso de no poder resolverlos, deberá insertar
instrucciones de NO-OPERACIÓN (NOP)** para eliminar los que persisten luego del
reordenado.

<!-- practica:inicio INL-SOL-02 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-SOL-02"></div>
<script type="application/json" id="in-INL-SOL-02">{"items":[{"id":"INL-SOL-02","tema":"soluciones-segmentacion","tema_nombre":"Soluciones a los riesgos de segmentación","consigna":"En LW R1,100(R2) seguido de SW R1,0(R10), ¿de dónde sale el dato adelantado?","opciones":[{"texto":"De la salida de M de LW hacia la entrada de M de SW.","explicacion":"Correcto. El dato ya está disponible en M aunque todavía no se escribió en R1 en la etapa W."},{"texto":"De la salida de X hacia la entrada de X.","explicacion":"Ése es el grupo que arranca con una instrucción aritmético-lógica. Un LW trae el dato de memoria, no de la ALU."},{"texto":"Del banco de registros, leído en el segundo semiciclo.","explicacion":"Ése es el truco para el conflicto estructural en el acceso al banco de registros."}],"correctas":[0],"fuente":"Teorías/05 Arq clase5 Algunas soluciones.pdf, fil. 12–28."},{"id":"INL-SOL-02","tema":"soluciones-segmentacion","tema_nombre":"Soluciones a los riesgos de segmentación","consigna":"¿Cuántos casos RAW identifica el nanoMIPS y en cuántos grupos se resuelven?","opciones":[{"texto":"5 casos en 5 caminos, uno por etapa.","explicacion":"Los casos no se corresponden con etapas sino con pares de instrucciones."},{"texto":"8 casos agrupados en 3 problemas de adelantamiento.","explicacion":"Correcto: M→M, M→X y X→X. Por eso alcanza con unos pocos multiplexores."},{"texto":"8 casos con 8 caminos independientes.","explicacion":"Son 8 casos, pero lo que hace manejable la implementación es que se resuelven con 3 caminos."}],"correctas":[1],"fuente":"Teorías/05 Arq clase5 Algunas soluciones.pdf, fil. 12–28."}],"temas":[]}</script>
<!-- practica:fin INL-SOL-02 -->

### 3. Soluciones a los conflictos por dependencia de control

El tercer tipo de riesgo es la presencia de **instrucciones de salto**, que pueden
ser de 2 tipos:

- **Incondicional:** la **dirección de destino se debe determinar lo más pronto
  posible** dentro del cauce, para reducir la penalización.
- **Condicional:** introduce el **riesgo adicional por la dependencia entre la
  condición de salto y el resultado dependiente de una instrucción previa**. Por
  ejemplo, en la instrucción **BEQ del nanoMIPS recién se calcula la dirección de
  salto durante la fase W**.

#### 3.a — Ciclos de parada

Igual que antes, **la forma más elemental de resolver el conflicto es agregando
tiempos muertos (ciclos de parada) hasta que desaparece el problema**. En el
nanoMIPS **se requerirían 3 ciclos de reloj** para empezar la instrucción
siguiente a la de salto, considerando que **se puede calcular el salto en el
primer semiciclo del ciclo W de BEQ** y **leer el resultado en el segundo
semiciclo del ciclo F de la instrucción a donde se salta**.

#### 3.b — Adelantar la resolución del salto a la etapa D

Se puede mejorar **modificando la ruta de datos para reducir la cantidad de ciclos
muertos, adelantando la resolución de los saltos a la etapa D**, donde se
decodifica y se accede a los registros.

**El objetivo del adelantamiento es evaluar tempranamente la condición de salto**,
usando por ejemplo un **restador extra a la salida del banco de registros**, en
lugar de esperar a la etapa X asociada a la ALU para determinar la condición de
igualdad de BEQ. Además se puede **agregar un sumador adicional para calcular la
dirección de salto**, en lugar de esperar a la etapa X con la ALU.

**El hardware agregado determina:**

> **si** la instrucción es BEQ **y** A = B
> **entonces** PC = PC + desplazamiento
>
> donde el desplazamiento se calcula con el modo de direccionamiento.

A la salida del BR se agrega **lógica para detectar en forma temprana la condición
de igualdad**, que **controla un MUX**. El MUX **selecciona el valor con el que se
va a cargar el PC**; una de sus entradas es el valor actual del PC con el
desplazamiento incluido en la instrucción de BEQ.

**Resultado: con la ruta de datos modificada, la respuesta del nanoMIPS a una
instrucción de salto BEQ pierde 1 solo ciclo de reloj, en lugar de los 3 que se
perdían originalmente.**

#### 3.c — Técnicas de tratamiento de saltos

En máquinas más complejas, la solución anterior **puede no ser tan sencilla de
implementar**. En general, las técnicas para mitigar el impacto de las
instrucciones de salto en la performance pueden ser de 2 tipos:

- **Técnicas por hardware:** resolver los conflictos a nivel de hardware mediante
  **predicción de saltos**.
- **Técnicas por software:** resolver los conflictos **a nivel del compilador**.

### Predicción de saltos por hardware

Se basan en **usar estrategias para predecir el resultado de la instrucción de
salto**. Pueden ser de 2 tipos:

- **Estáticas:** **no tienen en cuenta información previa** de la ejecución del
  programa.
- **Dinámicas:** **tienen en cuenta la historia previa** del programa en ejecución.

=== "Estáticas"

    Básicamente **se presume una condición** (salta o no salta) y se ejecuta en
    base a esa predicción.

    - **Predecir que nunca se salta:** asume que el salto no se producirá y por lo
      tanto **siempre capta la siguiente instrucción**.
    - **Predecir que siempre se salta:** asume que el salto se producirá y por lo
      tanto **siempre capta la instrucción destino** del salto.

    **En el nanoMIPS siempre capta la próxima instrucción, es decir, predice que
    no va a saltar. Si no salta no se pierde ningún ciclo; si salta se pierde 1
    ciclo.**

    | Ventajas | Desventajas |
    |---|---|
    | **Sencilla de implementar** | **La instrucción a descartar puede afectar el estado del procesador** (registros y/o memoria) |
    | **Pequeños cambios** en la Unidad de Control | *(mitigación)* En el nanoMIPS **el ciclo que se descarta es el de búsqueda de la instrucción (ciclo F), que no modifica el procesador** |
    | **Ruta de datos sin cambios** | |

=== "Dinámicas"

    Se basan en el **análisis de datos previos —la "historia"— sobre cómo se
    comporta el programa**, para predecir la acción. Ejemplos:

    **1. Conmutador saltar/no saltar.** Estando en una de las 2 condiciones
    (predecir que salta o predecir que no salta), **se requieren 2 predicciones
    fallidas consecutivas para conmutar al otro estado**. Tiene un **buen
    comportamiento en lazos** donde el resultado de una consulta —por ejemplo un
    contador que tiene que llegar a 0— **se puede repetir muchas veces antes de
    que cambie**.

    **2. Tabla de historia de saltos (BHT, *branch history table*).** Se implementa
    usando una **pequeña caché asociada a la etapa de búsqueda (F)**, con **3
    campos**:

    - Dirección de una instrucción que es del tipo bifurcación.
    - Dirección del destino o instrucción destino.
    - **N bits de estado** (historia de uso).

    Funcionamiento: cada vez que se precapta una instrucción **se busca en la
    caché BHT si la instrucción es de ramificación**; se toma una **decisión
    predictiva en función de los bits de la historia de uso**; si la predicción es
    saltar, **se capta la dirección de salto**; **si la predicción falla, se
    actualiza la tabla**; y si la instrucción de ramificación no estaba en la BHT,
    **se la carga como nueva entrada**.

    **3. Predicción según el código de operación.** Se basa en la suposición de que
    **algunas instrucciones de salto tienen mayor probabilidad de saltar o de no
    saltar**. Por ejemplo, si el salto involucra un **lazo que se repite muchas
    veces**, la condición para repetir el lazo ocurrirá muchas más veces que la de
    salida —que ocurrirá 1 sola vez—. **La tasa de acierto puede llegar a alcanzar
    un 75 %.**

    **4. Varios cauces (*multiple stream*), uno por cada opción de salto.** Se usan
    **cauces distintos (duplicando hardware)** para ejecutar simultáneamente el que
    corresponde a **no saltar** y el que corresponde a **saltar**. Cuando se
    determina el resultado de la ramificación, **se utiliza el cauce correcto y se
    descarta el incorrecto**. Como se captan simultáneamente 2 cauces, **aumentan
    las búsquedas**, lo que puede provocar **retardos en el acceso al bus y a los
    registros**. Y **si hay nuevos saltos en los cauces en ejecución se necesitan
    más cauces**, lo que **aumenta la complejidad del hardware**.

    **5. Precaptación del destino del salto (*prefetch branch target*).** Se
    **precapta la instrucción destino del salto**, además de las instrucciones
    siguientes a la bifurcación. La instrucción **se guarda hasta que se ejecute la
    instrucción de bifurcación**. **El IBM 360/91 usa este método.**

    **6. Buffer de bucles.** Se usa una **memoria muy rápida, gestionada por la
    etapa de captación**, que **contiene las últimas instrucciones recientemente
    buscadas**. Si hay una instrucción de salto, **el hardware comprueba si está en
    el buffer de bucles**; si es así, **la próxima instrucción se busca desde el
    buffer**. Es **muy eficaz para pequeños bucles y saltos, si el buffer es capaz
    de contener todo el bucle**. Funciona parecido a la caché, **sólo que contiene
    instrucciones consecutivas únicamente**.

<!-- practica:inicio INL-SOL-03 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-SOL-03"></div>
<script type="application/json" id="in-INL-SOL-03">{"items":[{"id":"INL-SOL-03","tema":"soluciones-segmentacion","tema_nombre":"Soluciones a los riesgos de segmentación","consigna":"¿Qué distingue a la predicción estática de la dinámica?","opciones":[{"texto":"La estática se hace por software y la dinámica por hardware.","explicacion":"Las dos son técnicas por hardware. Lo que se resuelve por software es el delay slot."},{"texto":"La estática se usa en RISC y la dinámica en CISC.","explicacion":"La teoría no hace esa división."},{"texto":"La estática no usa información previa; la dinámica usa la historia del programa.","explicacion":"Correcto. El nanoMIPS usa estática: predice que no salta, y si salta pierde 1 ciclo."},{"texto":"La estática necesita la BHT y la dinámica no.","explicacion":"Invertido: la BHT —tabla de historia de saltos— es una técnica dinámica."}],"correctas":[2],"fuente":"Teorías/05 Arq clase5 Algunas soluciones.pdf, fil. 40–52."}],"temas":[]}</script>
<!-- practica:fin INL-SOL-03 -->

### Resolución de saltos por software — el *delay slot*

Las técnicas por software **se basan en tratar de realizar trabajo útil mientras
el salto se resuelve**.

Cuando hay una instrucción de salto **se necesita 1 ciclo (o más) para determinar
si se va a ejecutar el salto o no. Ese tiempo se llama hueco o ranura de retardo
de salto (*branch delay slot*).**

- Hay máquinas que **captan y ejecutan siempre la instrucción siguiente a una
  instrucción de ramificación**, en lugar de descartarla.
- **El compilador puede tratar de insertar, en dichos huecos, instrucciones útiles
  que en lo posible no dependan del salto.** De esta manera **se elimina el
  conflicto y se hace trabajo útil**.
- Si no es posible insertar instrucciones, **se necesita agregar NOP** para evitar
  el conflicto.

**La forma de llenar los huecos es mediante el reordenamiento de instrucciones, y
ese trabajo lo hace el compilador.** Las instrucciones a reordenar pueden provenir
de **3 casos**:

| Caso | Origen de la instrucción | Comentario |
|---|---|---|
| **1** | **Instrucciones anteriores al salto** | **La mejor solución**: siempre deben ejecutarse y **van a ser útiles**. No siempre es posible |
| **2** | **Instrucciones del destino del salto** | Debe ser tal que **no modifique el estado del proceso aun cuando falle la predicción** |
| **3** | **Instrucciones a continuación del salto** | Ídem caso 2 |

<p class="fuentes">Fuente: <code>Teorías/05 Arq clase5 Algunas soluciones.pdf</code>, fil. 6, 7–11, 12–28, 29–31, 32–39, 40–52, 53–54.</p>

## Diagrama

### Los 3 riesgos y sus soluciones sobre el cauce del nanoMIPS

<!-- diagrama:inicio cauce-nanomips -->
<figure class="dg" data-esquema="cauce-nanomips" aria-label="Diagrama: Cauce de 5 etapas del nanoMIPS y los 3 tipos de riesgo"><div class="dg__titulo"><p class="dg__mnemo">F D X M W. La diagonal es el solapamiento: no acelera una instrucción, acelera la productividad.</p></div><div class="dg__parte dg-bloques"><p class="dg__pt">Las 5 etapas y su recurso</p><div class="dg__nodos"><div class="dg__n" data-rol="neutro" style="--i:0;--n:7;--h:205"><div class="dg__cab"><span class="dg__r">F · búsqueda de la instrucción</span><span class="dg__c">recurso: MI</span></div><div class="dg__d"><p><strong>MI</strong>: memoria de instrucciones.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:1;--n:7;--h:185"><div class="dg__cab"><span class="dg__r">D · decodificación y acceso a registros</span><span class="dg__c">recurso: BR</span></div><div class="dg__d"><p><strong>BR</strong>: banco de registros.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:2;--n:7;--h:265"><div class="dg__cab"><span class="dg__r">X · ejecución</span><span class="dg__c">recurso: ALU</span></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:3;--n:7;--h:290"><div class="dg__cab"><span class="dg__r">M · acceso a la memoria de datos</span><span class="dg__c">recurso: MD</span></div><div class="dg__d"><p><strong>MD</strong>: memoria de datos.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:4;--n:7;--h:320"><div class="dg__cab"><span class="dg__r">W · escritura del resultado</span><span class="dg__c">recurso: BR</span></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="clave" style="--i:5;--n:7;--h:25"><div class="dg__cab"><span class="dg__r">Registros sincrónicos entre etapas</span></div><div class="dg__d"><p>Entre cada etapa hay <strong>registros sincrónicos</strong>: en cada ciclo de reloj copian a la salida lo que tienen en la entrada. <strong>También se segmentan las señales de control</strong>, porque cada unidad funcional está operando con una instrucción distinta.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="clave" style="--i:6;--n:7;--h:45"><div class="dg__cab"><span class="dg__r">Qué fases usa cada instrucción</span></div><div class="dg__d"><ul><li><strong>LOAD</strong> — F D X M W · las 5</li><li><strong>STORE</strong> — F D X M · sin W</li><li><strong>Aritmética o lógica</strong> — F D X W · sin M</li><li><strong>Salto</strong> — F D X W · sin M</li></ul></div></div></div></div><div class="dg__parte dg-cauce"><p class="dg__pt">El solapamiento</p><div class="dg__grilla"><table><thead><tr><th></th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th></tr></thead><tbody><tr><th>Instrucción 1</th><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td><td></td><td></td><td></td><td></td></tr><tr><th>Instrucción 2</th><td></td><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td><td></td><td></td><td></td></tr><tr><th>Instrucción 3</th><td></td><td></td><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td><td></td><td></td></tr><tr><th>Instrucción 4</th><td></td><td></td><td></td><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td><td></td></tr><tr><th>Instrucción 5</th><td></td><td></td><td></td><td></td><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td></tr></tbody></table></div><p class="dg__ref"><span style="--h:205">F búsqueda</span><span style="--h:275">D decodificación</span><span style="--h:145">X ejecución</span><span style="--h:32">M memoria</span><span style="--h:2">W escritura</span></p><div class="dg__nodos"><div class="dg__n" data-rol="clave" style="--i:0;--n:1;--h:205"><div class="dg__cab"><span class="dg__r">Lo que hay que leer de la diagonal</span></div><div class="dg__d"><p>La <strong>primera instrucción termina en el ciclo 5</strong>, igual que sin segmentar: <strong>no se mejora la velocidad de cada instrucción</strong>. A partir de ahí <strong>termina una por ciclo</strong>: lo que mejora es la <strong>productividad (<em>throughput</em>)</strong>. Con K etapas: <strong>velocidad segmentada = K × velocidad secuencial</strong>.</p></div></div></div></div><div class="dg__parte dg-columnas"><p class="dg__pt">Los 3 riesgos y sus soluciones</p><div class="dg__nodos" style="--cols:3"><div class="dg__col dg__n" data-rol="mal" style="--h:340;--i:0"><div class="dg__cab"><span class="dg__col-h">1 · Estructural</span><span class="dg__col-c">conflicto por un recurso</span></div><div class="dg__sub"><div class="dg__n" data-rol="mal" style="--i:0;--n:2;--h:2"><div class="dg__cab"><span class="dg__r">El problema</span></div><div class="dg__d"><p>Conflicto por el uso de un <strong>recurso</strong>: memoria, ALU o registros. Ej.: con <strong>memoria única</strong>, F y M chocan cada vez que se solapan.</p></div></div><div class="dg__n" data-rol="ok" style="--i:1;--n:2;--h:145"><div class="dg__cab"><span class="dg__r">Soluciones — más hardware</span></div><div class="dg__d"><ul><li>① <strong>Duplicar</strong> recursos: sumadores además de la ALU</li><li>② <strong>Separar</strong> el recurso: <strong>MI y MD distintas</strong></li><li>③ <strong>Subdividir</strong> el acceso: escribir el registro en el</li></ul><p>1.er semiciclo y leerlo en el 2.º</p></div></div></div></div><div class="dg__col dg__n" data-rol="mal" style="--h:2;--i:1"><div class="dg__cab"><span class="dg__col-h">2 · Dependencia de datos</span><span class="dg__col-c">dos instrucciones comparten un dato</span></div><div class="dg__sub"><div class="dg__n" data-rol="mal" style="--i:0;--n:3;--h:2"><div class="dg__cab"><span class="dg__r">Los 3 tipos</span></div><div class="dg__d"><p><strong>RAW</strong> — lectura después de escritura · dependencia <strong>verdadera</strong> <strong>WAW</strong> — escritura después de escritura · dependencia de <strong>salida</strong>; sólo si las instrucciones se adelantan unas a otras <strong>WAR</strong> — escritura después de lectura · <strong>antidependencia</strong>; no se puede dar en el cauce simple</p></div></div><div class="dg__n" data-rol="ok" style="--i:1;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Soluciones</span></div><div class="dg__d"><p><strong>Por hardware:</strong> ciclos de parada · <strong>adelantamiento (<em>forwarding</em>)</strong> <strong>Por software:</strong> insertar NOP · <strong>reordenar el código</strong></p></div></div><div class="dg__n" data-rol="ok" style="--i:2;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Forwarding: 8 casos RAW, 3 caminos</span></div><div class="dg__d"><ul><li>① casos 1 y 4 → salida de <strong>M</strong> a entrada de <strong>M</strong></li><li>② casos 2, 3 y 7 → salida de <strong>M</strong> a entrada de <strong>X</strong></li><li>③ casos 5, 6 y 8 → salida de <strong>X</strong> a entrada de <strong>X</strong></li></ul><p>Se resuelven con <strong>MUX</strong> que controla una <strong>unidad de adelantamiento</strong>.</p></div></div></div></div><div class="dg__col dg__n" data-rol="mal" style="--h:24;--i:2"><div class="dg__cab"><span class="dg__col-h">3 · Dependencia de control</span><span class="dg__col-c">los saltos</span></div><div class="dg__sub"><div class="dg__n" data-rol="mal" style="--i:0;--n:3;--h:2"><div class="dg__cab"><span class="dg__r">El problema</span></div><div class="dg__d"><p>La ejecución de una instrucción <strong>depende de cómo se ejecute otra</strong>: las instrucciones de <strong>salto</strong>. En el nanoMIPS, <strong>BEQ recién calcula la dirección de salto en la fase W</strong> y se pierden <strong>3 ciclos</strong>.</p></div></div><div class="dg__n" data-rol="ok" style="--i:1;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Adelantar la resolución a D</span></div><div class="dg__d"><p>Con un restador extra a la salida del BR y un sumador para la dirección: <strong>se pierde 1 solo ciclo en vez de 3</strong>.</p></div></div><div class="dg__n" data-rol="ok" style="--i:2;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Predicción</span></div><div class="dg__d"><p><strong>Por hardware:</strong> estática —el nanoMIPS predice <strong>no saltar</strong>— o dinámica: conmutador, <strong>BHT</strong>, por código de operación, varios cauces, precaptación del destino, buffer de bucles. <strong>Por software:</strong> rellenar el <strong><em>delay slot</strong></em> reordenando.</p></div></div></div></div></div></div><p class="fuentes">Fuente: <code>Teorías/04 Arq clase4 Segmentación de cauce.pdf</code>, fil. 45–54 y 58–66; <code>Teorías/05 Arq clase5 Algunas soluciones.pdf</code>, fil. 6, 12–27, 32–39.</p></figure>
<!-- diagrama:fin cauce-nanomips -->

<p class="fuentes">Fuente: <code>Teorías/05 Arq clase5 Algunas soluciones.pdf</code>, fil. 6, 12–27 y 32–39, sobre el cauce de <code>Teorías/04 Arq clase4 Segmentación de cauce.pdf</code>, fil. 45–54.</p>

## Ventajas y desventajas o comparaciones

### Ciclos de parada vs. forwarding

| | **Ciclos de parada** | **Adelantamiento (*forwarding*)** |
|---|---|---|
| **Mecanismo** | Insertar tiempos muertos hasta que el conflicto desaparece | Pasar el resultado **directamente de una unidad funcional a otra** |
| **Hardware adicional** | Prácticamente ninguno | MUX + **unidad de adelantamiento** |
| **Impacto en performance** | **Reduce fuertemente la performance**; puede llegar a hacer inútil la segmentación | **Reduce o elimina** el impacto del conflicto |
| **Complejidad** | Mínima | *"Los cambios introducidos no son complicados de implementar, y sus resultados justifican ampliamente su uso"* |
| **Ejemplo del curso** | `LW R1,100(R2)` → `ADD R3,R1,R4`: **2 ciclos de parada** | `LW R1,100(R2)` → `SW R1,0(R10)`: adelantamiento salida M → entrada M |

### Soluciones por hardware vs. por software

| | **Por hardware** | **Por software** |
|---|---|---|
| **Quién la aplica** | El propio procesador | **El compilador** |
| **Transparencia** | Transparente al programador | **También transparente** al programador |
| **Datos** | Retardos, forwarding | NOP, reordenamiento de código |
| **Control (saltos)** | Predicción estática y dinámica | Rellenado del ***delay slot*** por reordenamiento |
| **Costo** | Hardware adicional (MUX, unidad de adelantamiento, BHT, cauces múltiples) | Ninguno en hardware; **riesgo de alterar el comportamiento del programa** si el reordenamiento se hace mal |

### Predicción estática vs. dinámica

| | **Estática** | **Dinámica** |
|---|---|---|
| **Información que usa** | **Ninguna previa** de la ejecución | **La historia previa** del programa en ejecución |
| **Variantes** | Predecir que nunca salta · predecir que siempre salta | Conmutador saltar/no saltar · BHT · según código de operación · varios cauces · precaptación del destino · buffer de bucles |
| **Costo en hardware** | **Mínimo**: pequeños cambios en la UC, ruta de datos sin cambios | Mayor: caché BHT, duplicación de cauces, memorias rápidas |
| **Precisión** | Baja | Mayor (ej.: predicción por código de operación **hasta 75 %** de acierto) |

### Los 3 casos de relleno del delay slot

| | **Caso 1 — antes del salto** | **Caso 2 — destino del salto** | **Caso 3 — a continuación del salto** |
|---|---|---|---|
| **Sirve siempre** | **Sí** | Sólo **si salta** | Sólo **si no salta** |
| **Requisito** | La instrucción no debe depender del salto | Su resultado **no debe alterar la lógica** si la predicción falla | Ídem |
| **Valoración de la teoría** | **La mejor opción** (no siempre es posible) | El compilador debe además **corregir el lugar a donde salta** | — |

<p class="fuentes">Fuente: <code>Teorías/05 Arq clase5 Algunas soluciones.pdf</code>, fil. 5, 8, 11, 28, 29, 41, 44, 54, 56–57.</p>

## Ejemplo del curso

### Reordenamiento en el delay slot — los 3 casos

Sobre una secuencia con `ADD R1,R2,R3` antes del salto y `SUB R4,R5,R6` como
candidata a rellenar el hueco:

**Caso 1.** El hueco **se rellena con una instrucción anterior al salto**. *Sirve
siempre, es la mejor opción* (no siempre es posible).

**Caso 2 — instrucción del destino del salto.** Como `ADD R1,R2,R3` **se requiere
ejecutar antes de la instrucción de salto**, no se puede reubicar después del
salto. El compilador **busca una instrucción a reubicar en el lugar a donde puede
llegar a saltar**, por ejemplo `SUB R4,R5,R6`: la **copia en el hueco y corrige el
lugar a donde salta** (`MULT R6,R7,R8`).

- **Si efectivamente salta:** la instrucción insertada **sirve y se adelantó
  trabajo**.
- **Si no salta:** la instrucción insertada **se ejecuta pero no sirve, y el
  resultado no debe alterar la lógica**. En otras palabras, el valor que se cargue
  en R4 **no sirve y no debe alterar la lógica del programa**.

**Caso 3 — instrucción a continuación del salto.** Mismo razonamiento, pero el
compilador busca la instrucción **a continuación de la de salto**.

- **Si no salta:** la insertada **sirve y se adelantó trabajo**.
- **Si salta:** **se ejecuta pero no sirve**, y su resultado no debe alterar la
  lógica.

**Estudios en 3 máquinas con delay slot:**

- Aproximadamente **el 60 % de los huecos se rellenan con instrucciones diferentes
  a NOP**.
- De ese 60 %, **entre el 80 y el 85 % corresponde a instrucciones útiles**.
- **En definitiva, el 50 % de los huecos (retardos) se aprovechan con instrucciones
  útiles.**

### Segmentación en el i80486

Como **ejemplo de procesador convencional (tipo CISC)** se analiza el Intel
**80486**, que tiene un cauce compuesto por **5 etapas, 2 de ellas de
decodificación**:

| Etapa | Nombre |
|---|---|
| **F** | Fetch |
| **D1** | Decode 1 |
| **D2** | Decode 2 |
| **EX** | Execute |
| **WB** | Write back |

**3 casos de secuencias de instrucciones y el comportamiento del cauce:**

| Caso | Situación | Penalización |
|---|---|---|
| **1** | 3 instrucciones de movimiento entre memoria y registro | **Sin penalización.** No hay retardo en el cauce por carga de un dato desde memoria |
| **2** | Carga que **utiliza un puntero**, con adelantamiento desde la etapa **EX a la D2** | **1 ciclo** |
| **3** | **Temporizado en una instrucción de bifurcación** | **2 ciclos** |

### nanoMIPS multifuncional — punto flotante

**En general es imprescindible que los procesadores dispongan de operaciones en
punto flotante. El modelo visto del nanoMIPS no las tiene.** Para agregarlas se
requiere:

- Agregar **instrucciones en PF** (ej.: `ADD.D`, `LD.D`).
- Agregar **registros de PF** (ej.: F1, F2, etc.).
- Agregar **hardware para las operaciones aritméticas** de suma, resta,
  multiplicación y división.

**El problema.** Los **tiempos de ejecución de las unidades de punto flotante son
muy distintos de los de la unidad de enteros**. Hasta ahora se había considerado
que todas las etapas del nanoMIPS **tenían la misma duración**, pero las unidades
funcionales de PF **pueden requerir varios ciclos** para completarse —por ejemplo,
**la división en punto flotante lleva muchos más ciclos que una suma de enteros**—.

> **Conclusión: cuando se incorpora punto flotante, no todas las etapas del cauce
> van a durar lo mismo.**

Si las unidades de PF tardan varios ciclos, **una secuencia de 2 instrucciones
consecutivas en punto flotante requeriría retardar la segunda hasta que la primera
se complete**:

```
ADD.D F1, F2, F3
ADD.D F4, F5, F6
```

No se puede empezar la segunda `ADD.D` hasta que no se termine la primera.

**La solución: segmentar las unidades funcionales de punto flotante.** Segmentando
las unidades de PF **se pueden iniciar nuevas instrucciones en PF sin haber
completado la actual**. En el esquema de la teoría se ha segmentado:

| Unidad de punto flotante | Etapas |
|---|---|
| **Suma en PF** | **4** |
| **Multiplicación en PF** | **10** |
| **División en PF** | **20** |

<p class="fuentes">Fuente: <code>Teorías/05 Arq clase5 Algunas soluciones.pdf</code>, fil. 55–58, 59–62, 63–68.</p>

## Repaso de este tema

Terminaste de leer. Ahora **producí**, que es lo que se evalúa:

<ul class="pract-repaso">
  <li><a href="../../practica/conceptos/?tema=soluciones-segmentacion">Armá la respuesta de Soluciones a los riesgos de segmentación</a></li>
  <li><a href="../../practica/quiz/?tema=soluciones-segmentacion">Quiz conceptual</a></li>
  <li><a href="../../practica/juego/?tema=soluciones-segmentacion">Contrarreloj sólo de este tema</a></li>
  <li><a href="../../practica/fichas/?tema=soluciones-segmentacion">Fichas de recuperación activa</a></li>
</ul>

## Preguntas de final sobre este tema

[:material-help-box: Ver el banco de preguntas de soluciones a la segmentación](../finales/temas/soluciones-segmentacion.md)

## Fuentes citadas

- `Teorías/05 Arq clase5 Algunas soluciones.pdf` — 69 filminas. Fuente primaria del
  tema.

**Referencias que da la propia cátedra** (fil. 69): W. Stallings, 5.ª ed., capítulo
11; Hwang & Briggs, *Computer Architecture & Parallel Processing*, capítulo 10.

<!-- stallings:inicio soluciones-segmentacion -->
<details class="st__det"><summary><strong>Dónde leer esto en Stallings</strong> <span>(2 capítulos)</span></summary><section class="st" data-tema="soluciones-segmentacion"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 12</span><span class="st__ct">Estructura y funcionamiento del procesador</span><span class="st__cp">pp. 437–484</span></p><ul class="st__secs"><li><span class="st__num">12.4</span><span class="st__t">Segmentación de instrucciones</span><span class="st__p">p.&nbsp;449</span></li></ul><p class="st__nota">Dentro de 12.4: <strong>el tratamiento de saltos</strong> —predicción, salto retardado, precaptación, buffer de bucles y las dos cadenas de captación—, que es la mitad de la clase 5.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 13</span><span class="st__ct">Computadores de repertorio reducido de instrucciones (RISC)</span><span class="st__cp">pp. 485–526</span></p><ul class="st__secs"><li><span class="st__num">13.5</span><span class="st__t">Segmentación en RISC</span><span class="st__p">p.&nbsp;506</span></li></ul><p class="st__nota"><strong>El salto retardado y la planificación del compilador</strong> están acá, con el ejemplo paso a paso.</p></div></section></details>
<!-- stallings:fin soluciones-segmentacion -->
