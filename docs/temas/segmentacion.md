# Segmentación de cauce

<!-- audio:inicio segmentacion -->
<div class="audio" data-slug="segmentacion"><p class="audio__cab"><strong>Escuchar esta ficha</strong><span class="audio__dur">18:52</span></p><audio class="audio__el" controls preload="none" src="/final-arquitectura-de-computadoras/audio/segmentacion.mp3"></audio><script type="application/json" class="audio__datos">{"slug": "segmentacion", "capitulos": [{"t": 0.0, "titulo": "Segmentación de cauce"}, {"t": 2.25, "titulo": "Definición"}, {"t": 33.7, "titulo": "Desarrollo"}, {"t": 774.93, "titulo": "Diagrama"}, {"t": 964.64, "titulo": "Ventajas y desventajas o comparaciones"}, {"t": 1038.69, "titulo": "Ejemplo del curso"}, {"t": 1096.68, "titulo": "Repaso de este tema"}, {"t": 1102.15, "titulo": "Preguntas de final sobre este tema"}, {"t": 1108.39, "titulo": "Fuentes citadas"}], "anexo": [{"id": "ac-tabla-1", "tipo": "tabla", "cols": ["Tipo", "Instrucciones", "Campos"]}, {"id": "ac-tabla-2", "tipo": "tabla", "cols": ["Modo", "Descripción"]}, {"id": "ac-tabla-3", "tipo": "tabla", "cols": ["Tipo", "Instrucción", "Pseudocódigo", "Descripción"]}, {"id": "ac-tabla-4", "tipo": "tabla", "cols": ["Fase", "Nombre", "¿En qué instrucciones ocurre?", "Qué hace"]}, {"id": "ac-tabla-5", "tipo": "tabla", "cols": ["Instrucción", "Secuencia", "Fases"]}, {"id": "ac-tabla-6", "tipo": "tabla", "cols": ["Etapa", "Duración"]}, {"id": "ac-formula-1", "tipo": "formula", "texto": "tiempo total = 6 horas."}, {"id": "ac-tabla-7", "tipo": "tabla", "cols": ["Segmento", "Qué hace", "Recurso"]}, {"id": "ac-formula-2", "tipo": "formula", "texto": "Vel. procesador segmentado = K × Vel. secuencial"}, {"id": "ac-tabla-8", "tipo": "tabla", "cols": ["Sigla", "Nombre", "Qué ocurre", "Observación"]}, {"id": "ac-tabla-9", "tipo": "tabla", "cols": ["Monociclo", "Multiciclo", "Segmentado"]}, {"id": "ac-tabla-10", "tipo": "tabla", "cols": ["Máquina", "Segmentado", "Secuencial", "Ciclos por instrucción"]}, {"id": "ac-tabla-11", "tipo": "tabla", "cols": ["Estructural", "Dependencia de datos", "Dependencia de control"]}, {"id": "ac-tabla-12", "tipo": "tabla", "cols": ["Modo", "Tiempo total"]}, {"id": "ac-tabla-13", "tipo": "tabla", "cols": ["Riesgo", "Instrucciones", "Resolución mostrada"]}]}</script><details class="audio__anexo"><summary><strong>Anexo</strong> <span>lo que el audio no puede leer (15 cosas)</span></summary><ol class="audio__lista"><li><a class="audio__nx" href="#ac-tabla-1">Tabla 1</a><span class="audio__que">Tipo · Instrucciones · Campos</span><span class="audio__donde">El procesador de referencia: el nanoMIPS</span></li><li><a class="audio__nx" href="#ac-tabla-2">Tabla 2</a><span class="audio__que">Modo · Descripción</span><span class="audio__donde">El procesador de referencia: el nanoMIPS</span></li><li><a class="audio__nx" href="#ac-tabla-3">Tabla 3</a><span class="audio__que">Tipo · Instrucción · Pseudocódigo · Descripción</span><span class="audio__donde">El procesador de referencia: el nanoMIPS</span></li><li><a class="audio__nx" href="#ac-tabla-4">Tabla 4</a><span class="audio__que">Fase · Nombre · ¿En qué instrucciones ocurre? · Qué hace</span><span class="audio__donde">Las 5 fases del ciclo de instrucción del nanoMIPS</span></li><li><a class="audio__nx" href="#ac-tabla-5">Tabla 5</a><span class="audio__que">Instrucción · Secuencia · Fases</span><span class="audio__donde">Las 5 fases del ciclo de instrucción del nanoMIPS</span></li><li><a class="audio__nx" href="#ac-tabla-6">Tabla 6</a><span class="audio__que">Etapa · Duración</span><span class="audio__donde">La analogía de la lavandería</span></li><li><a class="audio__nx" href="#ac-formula-1">Fórmula 1</a><span class="audio__que"><code>tiempo total = 6 horas.</code></span><span class="audio__donde">La analogía de la lavandería</span></li><li><a class="audio__nx" href="#ac-tabla-7">Tabla 7</a><span class="audio__que">Segmento · Qué hace · Recurso</span><span class="audio__donde">Segmentación en el nanoMIPS</span></li><li><a class="audio__nx" href="#ac-formula-2">Fórmula 2</a><span class="audio__que"><code>Vel. procesador segmentado = K × Vel. secuencial</code></span><span class="audio__donde">Análisis del rendimiento</span></li><li><a class="audio__nx" href="#ac-tabla-8">Tabla 8</a><span class="audio__que">Sigla · Nombre · Qué ocurre · Observación</span><span class="audio__donde">2. Riesgos por dependencia de datos</span></li><li><a class="audio__nx" href="#ac-tabla-9">Tabla 9</a><span class="audio__que">Monociclo · Multiciclo · Segmentado</span><span class="audio__donde">Monociclo vs. multiciclo vs. segmentado</span></li><li><a class="audio__nx" href="#ac-tabla-10">Tabla 10</a><span class="audio__que">Máquina · Segmentado · Secuencial · Ciclos por instrucción</span><span class="audio__donde">Rendimiento de la segmentación — ejemplos numéricos</span></li><li><a class="audio__nx" href="#ac-tabla-11">Tabla 11</a><span class="audio__que">Estructural · Dependencia de datos · Dependencia de control</span><span class="audio__donde">Comparación de los 3 tipos de riesgo</span></li><li><a class="audio__nx" href="#ac-tabla-12">Tabla 12</a><span class="audio__que">Modo · Tiempo total</span><span class="audio__donde">Analogía de la lavandería</span></li><li><a class="audio__nx" href="#ac-tabla-13">Tabla 13</a><span class="audio__que">Riesgo · Instrucciones · Resolución mostrada</span><span class="audio__donde">Riesgos concretos que muestra la teoría</span></li></ol></details></div>
<!-- audio:fin segmentacion -->

## Definición

**La segmentación del cauce (*pipelining*) consiste en:**

- **Descomponer el proceso de ejecución de las instrucciones en fases o etapas.**
- Las fases o etapas son **ejecutadas por unidades separadas y capaces de operar
  simultáneamente**.
- Las instrucciones **se van ejecutando a medida que se liberan las unidades**.
- Las instrucciones **no necesitan esperar la terminación de la previa** para
  comenzar a resolverse.

Es *una forma particularmente efectiva de organizar el hardware de la CPU para
realizar más de una tarea al mismo tiempo*. **Explota el paralelismo en el flujo
secuencial de instrucciones.**

<p class="fuentes">Fuente: <code>Teorías/04 Arq clase4 Segmentación de cauce.pdf</code>, fil. 31.</p>

## Desarrollo

### El procesador de referencia: el nanoMIPS

Para tratar estos temas es mejor usar **un modelo de procesador más sencillo** del
que se usó hasta ahora (8086 / MSX88). Se usa un **modelo de procesador
simplificado basado en el procesador MIPS**, que es un **procesador comercial tipo
RISC**.

**Características principales del nanoMIPS:**

- Palabra de memoria de **32 bits**.
- Espacio de direcciones de **64 bits** (virtual).
- **32 registros** de propósito general de 64 bits (R0..R31), **31 efectivos**.
- **El registro R0 es 0**: si referenciamos a R0 nos devuelve 0.
- Como son 32 registros, se requieren **5 bits** para identificarlos.

**Formato de instrucción — 3 tipos:**

| Tipo | Instrucciones | Campos |
|---|---|---|
| **I** | Acceso a memoria, únicamente **carga y almacenamiento** (`LOAD` y `STORE`) | **RS:** registro base · **RT:** registro fuente o destino de la transferencia · **Desp:** offset |
| **R** | **Aritméticas y lógicas**, únicamente **registro a registro** (no admite operaciones con memoria) | **RS:** operando 1 · **RT:** operando 2 · **RD:** resultado |
| **J** | **Salto** | **RS:** operando 1 · **RT:** operando 2 · **Destino:** desplazamiento respecto del PC (16 bits) |

**El acceso a la memoria se hace únicamente con las instrucciones tipo I. Por esta
razón a este tipo de máquinas se las identifica como máquina tipo
"LOAD/STORE".**

El formato es **muy regular** porque:

- Las instrucciones tienen **todas el mismo tamaño (32 bits)**.
- Los campos con referencias son **siempre los mismos**.

**Modos de direccionamiento.** Dispone **formalmente de 2**, pero considerando 2
casos especiales se obtienen **4 en total**:

| Modo | Descripción |
|---|---|
| **Inmediato** | Dato de 16 bits |
| **Indirecto con desplazamiento** | Suma de registro más un desplazamiento (distinto de 0) |
| **Indirecto vía registro** | Caso especial: si el **desplazamiento es 0** |
| **Directo absoluto** | Caso especial: si el desplazamiento es **vía registro R0** (que vale 0) |

**Repertorio básico de 8 instrucciones** —2 de movimiento de datos con memoria, 5
aritméticas y lógicas, 1 de salto condicional—:

| Tipo | Instrucción | Pseudocódigo | Descripción |
|---|---|---|---|
| I | `LW` | `LW RT, desp(RS)` | Carga registro RT desde memoria |
| I | `SW` | `SW RT, desp(RS)` | Almacena en memoria desde registro RT |
| R | `ADD` | `ADD RD, RS, RT` | Suma palabras en registros RS y RT, resultado en RD |
| R | `SUB` | `SUB RD, RS, RT` | Resta palabras en registros RS y RT, resultado en RD |
| R | `AND` | `AND RD, RS, RT` | AND de palabras en registros RS y RT, resultado en RD |
| R | `OR` | `OR RD, RS, RT` | OR de palabras en registros RS y RT, resultado en RD |
| R | `SLT` | `SLT RD, RS, RT` | Pone 1 en RD si RS es menor o igual que RT |
| J | `BEQ` | `BEQ RS, RT, destino` | Salta a 'destino' si RS es igual a RT |

### Ruta de datos, instrucciones y control

**Bloques identificables en la ruta de datos:**

- **Banco de registros:** compuesto por 32 registros (R0 = 0). Se pueden **leer 2
  registros al mismo tiempo** (doble entrada) y **escribir en 1 solo registro**.
- **ALU:** unidad de cálculo típica de **2 entradas y 1 salida**. En la entrada se
  pueden **seleccionar diferentes fuentes de datos**.
- **Unidad de cálculo de dirección de próxima instrucción:** calcula el próximo
  valor con el que se carga el PC. Puede ser el de la **instrucción consecutiva
  (PC+4)** o el resultado de **sumar un desplazamiento** (instrucción de salto).

**Existen 2 bancos de memoria:**

- **Memoria de instrucciones (MI):** sólo contiene el programa a ejecutar. Se
  accede **únicamente para lectura**, en la fase de búsqueda de la instrucción, y
  **sólo a través del PC**.
- **Memoria de datos (MD):** contiene los datos a leer o escribir. **Sólo se accede
  a través de las instrucciones LOAD y STORE.**

**Unidad de control (CU).** Es una unidad relativamente sencilla que **captura la
instrucción y a partir de ella genera las señales de control** requeridas por los
demás bloques operativos. En particular necesita el campo del **código de
operación (OPCODE)** —bits 31-26— para determinar qué tareas deberá realizar para
completar la instrucción corriente; con él genera señales como **RegWrite,
ALUSrc, MemWrite, MemToReg**, etc. El resto de los campos se usan para las
identificaciones restantes: RS selecciona 1 registro del banco, ídem RT y RD
cuando corresponda.

### Las 5 fases del ciclo de instrucción del nanoMIPS

| Fase | Nombre | ¿En qué instrucciones ocurre? | Qué hace |
|---|---|---|---|
| **F** | Búsqueda de instrucción (*Fetch*) | **Todas** | Busca y lee la instrucción en la memoria de instrucciones. **Actualiza el PC** sumando 4: cada instrucción ocupa 4 bytes, por lo que la próxima consecutiva está en la dirección actual + 4 |
| **D** | Decodificación (*Decode*) y acceso a registros | **Todas** | Decodifica la instrucción (del campo CODOP) y **accede al banco de registros**. Opcionalmente, extensión del signo del offset para el cálculo de la dirección efectiva |
| **X** | Ejecución (*Execute*) | **Todas** | Se ejecuta la operación en la **ALU** |
| **M** | Acceso a memoria (*Memory Access*) | **Sólo en LOAD y STORE** | Se accede a memoria |
| **W** | Almacenamiento en registro (*Writeback*) | En las que **almacenan un dato en un registro** | Escribe en el registro. También es en esta fase cuando puede calcularse el desplazamiento a sumar al PC en instrucciones de salto |

**Qué fases usa cada instrucción:**

| Instrucción | Secuencia | Fases |
|---|---|---|
| **LOAD** | F-D-X-M-W | **5**: requiere todas |
| **STORE** | F-D-X-M | **4**: no tiene fase W |
| **Aritmético/lógica** | F-D-X-W | **4**: no tiene fase M |
| **Salto** | F-D-X-W | **4**: no tiene fase M |

??? example "Detalle de la ejecución de cada tipo de instrucción"

    === "LOAD"

        - **Fase F:** lee la instrucción. Los bits 26–31 son leídos por la UC; los
          bits 21–25 identifican **RS** (registro puntero); los bits 16–20
          identifican **RT** (destino o de escritura); los bits 0–15 son el
          **desplazamiento** a sumar al RS.
        - **Fase D:** la UC decodifica la instrucción y se accede al registro RS.
        - **Fase X:** se calcula la **dirección efectiva** donde está el operando
          a cargar en RT, como el valor de RS más el desplazamiento (inmediato).
        - **Fase M:** con la dirección efectiva se accede a la memoria de datos y
          se **lee el dato** a cargar en RT.
        - **Fase W:** el dato de la memoria **se carga en el registro RT**.

    === "STORE"

        - **Fase F:** igual que LOAD: bits 26–31 a la UC, 21–25 → RS, 16–20 → RT,
          0–15 → desplazamiento.
        - **Fase D:** la UC decodifica y se accede al registro RS.
        - **Fase X:** se calcula la **dirección efectiva** donde se va a almacenar
          el operando cargado en RT, como RS + desplazamiento.
        - **Fase M:** con la dirección efectiva se accede a la memoria de datos y
          se **carga el dato almacenado en RT**.
        - **Fase W:** **no hay.**

    === "ADD"

        - **Fase F:** lee la instrucción. Bits 26–31 a la UC; bits 21–25 → **RS**
          (1.er operando); bits 16–20 → **RT** (2.º operando); bits 11–15 → **RD**
          (registro destino).
        - **Fase D:** la UC decodifica y se accede a **los registros RS y RT**.
        - **Fase X:** se **suman los contenidos** de RS y RT.
        - **Fase M:** **no hay.**
        - **Fase W:** se **escribe el resultado en RD**.

### Los 3 modos de ejecución

=== "Monociclo"

    Cada vez que el PC envía una dirección a la memoria de instrucciones, se
    accede a una nueva instrucción. **Como no hay registros sincrónicos
    intercalados** en las trayectorias de datos e instrucciones, el dato **fluye
    por las unidades funcionales** (registros, ALU, memoria, MUX, etc.) hasta que
    se completa la ejecución de la instrucción. **No se inicia un nuevo ciclo de
    instrucción hasta que el PC se carga con un nuevo valor.** Si el PC está
    sincronizado con el reloj de la CPU, **en cada ciclo de reloj se inicia una
    nueva instrucción**.

    - **El período del reloj se hace con el tiempo necesario para completar la
      instrucción más lenta.**
    - En las instrucciones más rápidas el procesador **"espera" el fin del ciclo**
      para continuar.
    - **La eficiencia depende del tiempo de resolución de la instrucción más
      lenta.**

=== "Multiciclo"

    En la ejecución monociclo el ciclo de reloj se hace en función de la
    instrucción "más larga", es decir la de **LOAD**. Las instrucciones "más
    cortas" tienen que esperar hasta que se complete el período de reloj. **Si la
    tasa de instrucciones cortas es mucho mayor que la de las largas, se puede
    perder mucho tiempo inútilmente.**

    La solución es **fijar un ciclo de reloj más pequeño y disponer que cada
    instrucción ocupe varios períodos de reloj**.

    - Cada instrucción requiere **varios ciclos de reloj**.
    - Las instrucciones más rápidas **usan menos ciclos** que las más lentas.
    - **El ciclo de instrucción es variable y se ajusta al tipo de instrucción.**

=== "Segmentado (pipeline)"

    Las etapas se **solapan**: mientras una instrucción está en la etapa X, la
    siguiente está en D y la siguiente en F. Ver el desarrollo completo más abajo.

### La analogía de la lavandería

Para entender el concepto de segmentación de una tarea repetitiva, la teoría
analiza el "proceso" de una **lavandería** con 3 etapas, ejecutadas en **3
sectores (estaciones) separados**:

| Etapa | Duración |
|---|---|
| Lavado | 30 minutos |
| Secado | 40 minutos |
| Despacho | 20 minutos |

**Ejecución secuencial.** Cuando se termina con un encargue recién se empieza con
el siguiente. Cada tarea (A, B, C, D) requiere en total 90 minutos (30+40+20) →
**tiempo total = 6 horas**.

**Ejecución solapada.** Como las unidades funcionales son distintas, **pueden
operar en forma simultánea**. Solapando las tareas A, B, C y D se consigue
realizarlas en **3 horas 30 minutos**, en lugar de las 6 horas del modelo
secuencial.

**Cada tarea sigue llevando exactamente el mismo tiempo: 90 minutos. La mejora se
obtiene debido al solapamiento** de las tareas de las distintas unidades
funcionales. Este concepto se puede aplicar al proceso repetitivo de ejecutar una
secuencia de instrucciones.

### Segmentación en el nanoMIPS

**Los 5 segmentos del nanoMIPS** y los recursos que usan:

| Segmento | Qué hace | Recurso |
|---|---|---|
| **F** | Búsqueda de la instrucción | **MI** — memoria de instrucciones |
| **D** | Decodificación y acceso a registros | **BR** — banco de registros |
| **X** | Ejecución | **ALU** |
| **M** | Acceso a la memoria de datos | **MD** — memoria de datos |
| **W** | Escritura del resultado en el banco de registros | **BR** |

**Cómo se implementa.** Para aplicar la segmentación hay que **dividir (segmentar)
el cauce de los datos en etapas**, y la forma de hacerlo es **usando registros
sincrónicos entre cada etapa**. Los datos avanzan de etapa a etapa **en cada ciclo
de reloj**, que es cuando el registro de separación de la etapa **copia a la
salida lo que tiene en su entrada**.

**También hay que segmentar el control.** Así como se segmenta el cauce de los
datos, **también se debe hacer lo mismo con las señales que controlan las unidades
funcionales** (MI, BR, ALU, MD, BR), porque **cada unidad funcional está operando
con diferentes instrucciones**, en diferentes estados de ejecución. Por ejemplo:
mientras el BR está buscando los operandos de la instrucción I1, la MI estará
buscando la instrucción I2. Las señales de control **se segmentan igual que el
cauce de datos, usando registros sincrónicos entre cada etapa**.

**Comportamiento con una secuencia de 5 instrucciones:**

- Se considera que **cada instrucción requiere 5 ciclos de reloj**, uno por cada
  segmento (F-D-X-M-W).
- **En cada ciclo se incorpora una nueva instrucción**, sin haber completado las
  anteriores.
- **La primera instrucción se termina en el período de reloj 5**; hasta ese ciclo
  no se había resuelto ninguna instrucción.
- **A partir del quinto ciclo, se termina 1 instrucción por ciclo.**
- Notar que en el quinto ciclo el procesador está **ejecutando 5 instrucciones
  simultáneamente, pero en distintas fases**.

<!-- practica:inicio INL-SEG-01 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-SEG-01"></div>
<script type="application/json" id="in-INL-SEG-01">{"items":[{"id":"INL-SEG-01","tema":"segmentacion","tema_nombre":"Segmentación de cauce","consigna":"Con 5 etapas y una instrucción entrando por ciclo, ¿en qué ciclo termina la PRIMERA?","opciones":[{"texto":"En el ciclo 1: por eso se llama segmentado.","explicacion":"En el ciclo 1 la primera instrucción recién entra a la etapa F."},{"texto":"En el ciclo 3, a mitad del cauce.","explicacion":"Tiene que atravesar las 5 etapas completas."},{"texto":"En el ciclo 5, y a partir de ahí se termina 1 por ciclo.","explicacion":"Correcto. En el quinto ciclo hay 5 instrucciones en vuelo, cada una en una fase distinta."},{"texto":"En el ciclo 10, porque cada etapa lleva 2 ciclos.","explicacion":"Cada etapa lleva 1 ciclo de reloj en el modelo del nanoMIPS."}],"correctas":[2],"fuente":"Teorías/04 Arq clase4 Segmentación de cauce.pdf, fil. 45–54."}],"temas":[]}</script>
<!-- practica:fin INL-SEG-01 -->

### Análisis del rendimiento

**El máximo rendimiento teórico se obtiene cuando se completa una instrucción en
cada ciclo de reloj.** En esas condiciones **todas las unidades funcionales están
trabajando simultáneamente con distintas instrucciones**.

Si **K** es el número de etapas del cauce, entonces:

> **Vel. procesador segmentado = K × Vel. secuencial**

**El incremento potencial de la segmentación del cauce es proporcional al número
de etapas del cauce.**

!!! important "Lo que la segmentación NO mejora"
    **No se mejora la velocidad de ejecución de la instrucción.** La segmentación
    **incrementa la productividad (*throughput*)**, es decir, la **cantidad de
    instrucciones resueltas en un período de tiempo determinado**.

**Suposiciones del análisis anterior:**

- Todas las tareas o segmentos **duran la misma cantidad de ciclos de reloj**.
- Todas las instrucciones **siempre pasan por todas las mismas etapas**.
- Todas las etapas **pueden ser manejadas en paralelo** (no hay conflictos para
  usarlas simultáneamente).
- **No se consideraron instrucciones de salto.**

**Correcciones para un análisis realista:**

1. **No todas las instrucciones necesitan todas las etapas.** Ej.: en el nanoMIPS
   la instrucción `SW RT, inmed(RS)` no utiliza W. Ej.: en el MSX88, un
   `MOV AX, mem` no requiere X.
2. **No todas las etapas pueden ser manejadas en paralelo.** Ej.: si la memoria no
   estuviera dividida y fuera una sola, los segmentos F (búsqueda de la
   instrucción) y M (acceso a memoria) accederían ambos a la misma memoria.
3. **Los programas tienen instrucciones de salto.**

<!-- practica:inicio INL-SEG-02 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-SEG-02"></div>
<script type="application/json" id="in-INL-SEG-02">{"items":[{"id":"INL-SEG-02","tema":"segmentacion","tema_nombre":"Segmentación de cauce","consigna":"Éste es EL punto que más se pierde en el examen. ¿Qué mejora la segmentación?","opciones":[{"texto":"La velocidad de ejecución de cada instrucción.","explicacion":"La teoría lo niega textualmente: «no se mejora la velocidad de ejecución de la instrucción»."},{"texto":"La productividad: cantidad de instrucciones resueltas por unidad de tiempo.","explicacion":"Correcto. Es el throughput, y conviene decirlo con esas palabras en la hoja."},{"texto":"El tiempo de acceso a memoria.","explicacion":"Eso es asunto de la caché, no del cauce."},{"texto":"La cantidad de etapas del cauce.","explicacion":"Las etapas las fija el diseño; la segmentación las solapa."}],"correctas":[1],"fuente":"Teorías/04 Arq clase4 Segmentación de cauce.pdf, fil. 55."}],"temas":[]}</script>
<!-- practica:fin INL-SEG-02 -->

### Los riesgos (conflictos)

**Los conflictos que aparecen al tener en cuenta esas correcciones se denominan
riesgos. Existen 3 tipos:**

#### 1. Riesgos estructurales

Son **conflictos provocados por el uso de los "recursos"**. Los recursos
típicamente son: **memoria, ALU, registros**.

**Ejemplo — la memoria.** Si la memoria del nanoMIPS fuera una sola (instrucciones
y datos), habría un conflicto **cada vez que se solapan los ciclos M y F**. Por
esta razón **la memoria del nanoMIPS está dividida en MI y MD**, de manera de
reducir los conflictos por accesos a memoria.

Otra opción para evitar el conflicto por el acceso a un recurso es **retardar
(retrasar) la ejecución de la tarea** los ciclos de reloj necesarios hasta que
desaparece el conflicto. Pero **al perder ciclos de reloj se pierde tiempo y baja
la performance** del procesador. Y además, **el retraso puede generar nuevos
conflictos** que también deben resolverse de alguna manera.

#### 2. Riesgos por dependencia de datos

Son **conflictos originados entre 2 o más instrucciones que comparten un mismo
dato**. Por ejemplo, una instrucción produce un resultado que lo necesita otra,
ambas dentro del cauce de datos. Hay riesgo **cuando un dato es usado en 2 o más
segmentos del cauce**: **los operandos fuente o destino de una instrucción no
están disponibles en el momento en que se necesitan** en una etapa determinada del
cauce.

**Los 3 tipos de dependencias de datos:**

| Sigla | Nombre | Qué ocurre | Observación |
|---|---|---|---|
| **RAW** | Lectura después de escritura — **dependencia verdadera / real** | Una instrucción **escribe** un dato que otra **lee** posteriormente | — |
| **WAW** | Escritura después de escritura — **dependencia de salida** | Una instrucción **escribe** un dato que otra **escribe** posteriormente | **Sólo ocurre si se permite que las instrucciones se adelanten unas a otras** (alteración en la secuencia de ejecución) |
| **WAR** | Escritura después de lectura — **antidependencia** | Una instrucción **lee** un dato que otra **escribe** posteriormente | **No se puede dar en nuestro cauce simple** |

#### 3. Riesgos por dependencia de control

Son **conflictos que ocurren cuando la ejecución de una instrucción depende de
cómo se ejecute otra** —por ejemplo, un salto y los 2 posibles caminos—. Pueden
ocurrir cuando se va a ejecutar una **instrucción de salto condicional**: una
instrucción tiene que **calcular el nuevo valor que modifica el PC**, y **la
próxima instrucción no puede comenzar hasta que no se resuelva el salto**.

<!-- practica:inicio INL-SEG-03 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-SEG-03"></div>
<script type="application/json" id="in-INL-SEG-03">{"items":[{"id":"INL-SEG-03","tema":"segmentacion","tema_nombre":"Segmentación de cauce","consigna":"¿Cuál de las 3 dependencias de datos NO puede darse en el cauce simple del nanoMIPS?","opciones":[{"texto":"RAW","explicacion":"Es la dependencia verdadera y sí ocurre: es la del ejemplo LW seguido de ADD."},{"texto":"WAW","explicacion":"Sólo ocurre si las instrucciones se adelantan unas a otras, pero no es la que la teoría descarta de plano."},{"texto":"WAR","explicacion":"Correcto. La antidependencia: la teoría dice que no se puede dar en nuestro cauce simple."},{"texto":"Las tres se dan siempre.","explicacion":"WAW y WAR recién aparecen con emisión o finalización desordenada, que es tema de la clase 8."}],"correctas":[2],"fuente":"Teorías/04 Arq clase4 Segmentación de cauce.pdf, fil. 58–66."}],"temas":[]}</script>
<!-- practica:fin INL-SEG-03 -->

### Soluciones básicas por retardo

La clase 4 muestra la solución elemental —**parar el cauce**— para los tres tipos:

- **Estructural:** se retrasa el inicio de `AND R9,R10,R11` **1 ciclo** (ciclo de
  parada) para evitar el conflicto con `LW R1,100(R2)`.
- **Dependencia de datos:** se retrasa la decodificación D de `ADD R3,R1,R4`
  **3 ciclos** para esperar a tener disponible el dato de `LW R1,100(R2)`. Se
  considera que la **escritura W de LW se hace en el primer medio ciclo** y se
  puede **leer por ADD en el segundo semiciclo**.

    !!! warning "Las filminas dicen 3 acá y 2 en la clase 5"
        Verificado en los PDF originales el 10/12/2026. Con la **misma
        justificación del medio ciclo**, las dos clases dan números distintos
        para el mismo ejemplo:

        - **Clase 4, fil. 62:** *«Se retrasa la decodificación D de la
          instrucción ADD R3,R1,R4 **3 ciclos**»*.
        - **Clase 5, fil. 10:** *«…entonces agregando **2 ciclos de parada**,
          como se muestra…»* —y es la que trae el cronograma dibujado—.

        **No es un error de transcripción del sitio: está así en la cátedra.**
        Si el enunciado pide contar ciclos de parada, conviene escribir el
        razonamiento —W escribe en el primer medio ciclo, D lee en el segundo—
        y no sólo el número, que es lo que las dos clases comparten.

        Por eso la animación de arriba **no anima este ejemplo**: anima el
        forwarding de `LW` → `SW`, que las filminas dan sin contradicción.
- **Dependencia de control:** se retrasan **3 ciclos** la próxima instrucción,
  hasta que se resuelva el cálculo de la instrucción de salto.

Las soluciones más elaboradas están en la clase 5:
[ver soluciones a los riesgos de segmentación](soluciones-segmentacion.md).

<p class="fuentes">Fuente: <code>Teorías/04 Arq clase4 Segmentación de cauce.pdf</code>, fil. 4–16, 17–26, 27–30, 31–36, 45–54, 55–57, 58–66.</p>

## Diagrama

### Cauce de 5 etapas del nanoMIPS con los 3 tipos de riesgo

Es el diagrama que hay que poder dibujar de memoria. Mirá primero cómo se
solapan las instrucciones y de dónde sale el dato en el adelantamiento:

<motor-leccion escena="cauce-nanomips" paso-a-paso></motor-leccion>

<!-- diagrama:inicio cauce-nanomips -->
<figure class="dg" data-esquema="cauce-nanomips" aria-label="Diagrama: Cauce de 5 etapas del nanoMIPS y los 3 tipos de riesgo"><div class="dg__titulo"><p class="dg__mnemo">F D X M W. La diagonal es el solapamiento: no acelera una instrucción, acelera la productividad.</p></div><div class="dg__parte dg-bloques"><p class="dg__pt">Las 5 etapas y su recurso</p><div class="dg__nodos"><div class="dg__n" data-rol="neutro" style="--i:0;--n:7;--h:205"><div class="dg__cab"><span class="dg__r">F · búsqueda de la instrucción</span><span class="dg__c">recurso: MI</span></div><div class="dg__d"><p><strong>MI</strong>: memoria de instrucciones.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:1;--n:7;--h:185"><div class="dg__cab"><span class="dg__r">D · decodificación y acceso a registros</span><span class="dg__c">recurso: BR</span></div><div class="dg__d"><p><strong>BR</strong>: banco de registros.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:2;--n:7;--h:265"><div class="dg__cab"><span class="dg__r">X · ejecución</span><span class="dg__c">recurso: ALU</span></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:3;--n:7;--h:290"><div class="dg__cab"><span class="dg__r">M · acceso a la memoria de datos</span><span class="dg__c">recurso: MD</span></div><div class="dg__d"><p><strong>MD</strong>: memoria de datos.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:4;--n:7;--h:320"><div class="dg__cab"><span class="dg__r">W · escritura del resultado</span><span class="dg__c">recurso: BR</span></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="clave" style="--i:5;--n:7;--h:25"><div class="dg__cab"><span class="dg__r">Registros sincrónicos entre etapas</span></div><div class="dg__d"><p>Entre cada etapa hay <strong>registros sincrónicos</strong>: en cada ciclo de reloj copian a la salida lo que tienen en la entrada. <strong>También se segmentan las señales de control</strong>, porque cada unidad funcional está operando con una instrucción distinta.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="clave" style="--i:6;--n:7;--h:45"><div class="dg__cab"><span class="dg__r">Qué fases usa cada instrucción</span></div><div class="dg__d"><ul><li><strong>LOAD</strong> — F D X M W · las 5</li><li><strong>STORE</strong> — F D X M · sin W</li><li><strong>Aritmética o lógica</strong> — F D X W · sin M</li><li><strong>Salto</strong> — F D X W · sin M</li></ul></div></div></div></div><div class="dg__parte dg-cauce"><p class="dg__pt">El solapamiento</p><div class="dg__grilla"><table><thead><tr><th></th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th></tr></thead><tbody><tr><th>Instrucción 1</th><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td><td></td><td></td><td></td><td></td></tr><tr><th>Instrucción 2</th><td></td><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td><td></td><td></td><td></td></tr><tr><th>Instrucción 3</th><td></td><td></td><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td><td></td><td></td></tr><tr><th>Instrucción 4</th><td></td><td></td><td></td><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td><td></td></tr><tr><th>Instrucción 5</th><td></td><td></td><td></td><td></td><td class="et" data-e="F" style="--h:205">F</td><td class="et" data-e="D" style="--h:275">D</td><td class="et" data-e="X" style="--h:145">X</td><td class="et" data-e="M" style="--h:32">M</td><td class="et" data-e="W" style="--h:2">W</td></tr></tbody></table></div><p class="dg__ref"><span style="--h:205">F búsqueda</span><span style="--h:275">D decodificación</span><span style="--h:145">X ejecución</span><span style="--h:32">M memoria</span><span style="--h:2">W escritura</span></p><div class="dg__nodos"><div class="dg__n" data-rol="clave" style="--i:0;--n:1;--h:205"><div class="dg__cab"><span class="dg__r">Lo que hay que leer de la diagonal</span></div><div class="dg__d"><p>La <strong>primera instrucción termina en el ciclo 5</strong>, igual que sin segmentar: <strong>no se mejora la velocidad de cada instrucción</strong>. A partir de ahí <strong>termina una por ciclo</strong>: lo que mejora es la <strong>productividad (<em>throughput</em>)</strong>. Con K etapas: <strong>velocidad segmentada = K × velocidad secuencial</strong>.</p></div></div></div></div><div class="dg__parte dg-columnas"><p class="dg__pt">Los 3 riesgos y sus soluciones</p><div class="dg__nodos" style="--cols:3"><div class="dg__col dg__n" data-rol="mal" style="--h:340;--i:0"><div class="dg__cab"><span class="dg__col-h">1 · Estructural</span><span class="dg__col-c">conflicto por un recurso</span></div><div class="dg__sub"><div class="dg__n" data-rol="mal" style="--i:0;--n:2;--h:2"><div class="dg__cab"><span class="dg__r">El problema</span></div><div class="dg__d"><p>Conflicto por el uso de un <strong>recurso</strong>: memoria, ALU o registros. Ej.: con <strong>memoria única</strong>, F y M chocan cada vez que se solapan.</p></div></div><div class="dg__n" data-rol="ok" style="--i:1;--n:2;--h:145"><div class="dg__cab"><span class="dg__r">Soluciones — más hardware</span></div><div class="dg__d"><ul><li>① <strong>Duplicar</strong> recursos: sumadores además de la ALU</li><li>② <strong>Separar</strong> el recurso: <strong>MI y MD distintas</strong></li><li>③ <strong>Subdividir</strong> el acceso: escribir el registro en el</li></ul><p>1.er semiciclo y leerlo en el 2.º</p></div></div></div></div><div class="dg__col dg__n" data-rol="mal" style="--h:2;--i:1"><div class="dg__cab"><span class="dg__col-h">2 · Dependencia de datos</span><span class="dg__col-c">dos instrucciones comparten un dato</span></div><div class="dg__sub"><div class="dg__n" data-rol="mal" style="--i:0;--n:3;--h:2"><div class="dg__cab"><span class="dg__r">Los 3 tipos</span></div><div class="dg__d"><p><strong>RAW</strong> — lectura después de escritura · dependencia <strong>verdadera</strong> <strong>WAW</strong> — escritura después de escritura · dependencia de <strong>salida</strong>; sólo si las instrucciones se adelantan unas a otras <strong>WAR</strong> — escritura después de lectura · <strong>antidependencia</strong>; no se puede dar en el cauce simple</p></div></div><div class="dg__n" data-rol="ok" style="--i:1;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Soluciones</span></div><div class="dg__d"><p><strong>Por hardware:</strong> ciclos de parada · <strong>adelantamiento (<em>forwarding</em>)</strong> <strong>Por software:</strong> insertar NOP · <strong>reordenar el código</strong></p></div></div><div class="dg__n" data-rol="ok" style="--i:2;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Forwarding: 8 casos RAW, 3 caminos</span></div><div class="dg__d"><ul><li>① casos 1 y 4 → salida de <strong>M</strong> a entrada de <strong>M</strong></li><li>② casos 2, 3 y 7 → salida de <strong>M</strong> a entrada de <strong>X</strong></li><li>③ casos 5, 6 y 8 → salida de <strong>X</strong> a entrada de <strong>X</strong></li></ul><p>Se resuelven con <strong>MUX</strong> que controla una <strong>unidad de adelantamiento</strong>.</p></div></div></div></div><div class="dg__col dg__n" data-rol="mal" style="--h:24;--i:2"><div class="dg__cab"><span class="dg__col-h">3 · Dependencia de control</span><span class="dg__col-c">los saltos</span></div><div class="dg__sub"><div class="dg__n" data-rol="mal" style="--i:0;--n:3;--h:2"><div class="dg__cab"><span class="dg__r">El problema</span></div><div class="dg__d"><p>La ejecución de una instrucción <strong>depende de cómo se ejecute otra</strong>: las instrucciones de <strong>salto</strong>. En el nanoMIPS, <strong>BEQ recién calcula la dirección de salto en la fase W</strong> y se pierden <strong>3 ciclos</strong>.</p></div></div><div class="dg__n" data-rol="ok" style="--i:1;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Adelantar la resolución a D</span></div><div class="dg__d"><p>Con un restador extra a la salida del BR y un sumador para la dirección: <strong>se pierde 1 solo ciclo en vez de 3</strong>.</p></div></div><div class="dg__n" data-rol="ok" style="--i:2;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Predicción</span></div><div class="dg__d"><p><strong>Por hardware:</strong> estática —el nanoMIPS predice <strong>no saltar</strong>— o dinámica: conmutador, <strong>BHT</strong>, por código de operación, varios cauces, precaptación del destino, buffer de bucles. <strong>Por software:</strong> rellenar el <strong><em>delay slot</strong></em> reordenando.</p></div></div></div></div></div></div><p class="fuentes">Fuente: <code>Teorías/04 Arq clase4 Segmentación de cauce.pdf</code>, fil. 45–54 y 58–66; <code>Teorías/05 Arq clase5 Algunas soluciones.pdf</code>, fil. 6, 12–27, 32–39.</p></figure>
<!-- diagrama:fin cauce-nanomips -->

<p class="fuentes">Fuente: <code>Teorías/04 Arq clase4 Segmentación de cauce.pdf</code>, fil. 45–54 y 58–66, con las soluciones de <code>Teorías/05 Arq clase5 Algunas soluciones.pdf</code>, fil. 6, 12–27 y 32–39.</p>

## Ventajas y desventajas o comparaciones

### Monociclo vs. multiciclo vs. segmentado

| | **Monociclo** | **Multiciclo** | **Segmentado** |
|---|---|---|---|
| **Ciclo de reloj** | Fijado por la **instrucción más lenta** (LOAD) | **Más pequeño**; cada instrucción ocupa varios períodos | Un ciclo por etapa |
| **Ciclos por instrucción** | 1 (largo) | **Variable**, se ajusta al tipo de instrucción | 1 por etapa, pero **solapadas** |
| **Problema que resuelve** | — | Las instrucciones cortas **no desperdician** el resto del ciclo | Las unidades funcionales **no quedan ociosas** |
| **Desventaja** | Si hay muchas instrucciones cortas **se pierde mucho tiempo inútilmente**; la eficiencia depende de la instrucción más lenta | Sigue ejecutando **de a una instrucción por vez** | Aparecen los **riesgos** |

### Rendimiento de la segmentación — ejemplos numéricos

| Máquina | Segmentado | Secuencial | Ciclos por instrucción |
|---|---|---|---|
| **3 etapas (F, D, E)**, 3 instrucciones | **5 ciclos** | **9 ciclos** | 3 en ambos casos |
| **4 etapas (F, D, E, W)**, 5 instrucciones | **8 ciclos** | **20 ciclos** (5 × 4) | 4 en ambos casos |

**En ambos casos cada instrucción sigue requiriendo la misma cantidad de ciclos de
reloj.** La ganancia es en throughput, no en latencia individual.

### Conclusiones sobre la segmentación

- El comportamiento de un procesador ejecutando una secuencia de instrucciones **se
  comporta de forma similar a una línea de montaje** en una planta de manufactura.
- Cada instrucción pasa, durante su ejecución, por varias etapas; **en cada una se
  realiza sólo una parte del todo**.
- **La entrada de una nueva instrucción puede hacerse antes de que se terminen las
  anteriores.** Por lo tanto **varias instrucciones están siendo manipuladas
  simultáneamente, cada una en un estado de ejecución distinto**.
- Dado que el procesador tarda menos tiempo en resolver un conjunto de
  instrucciones, **la segmentación mejora las prestaciones a nivel de diseño del
  hardware**.
- Como **el programador no interviene** en la segmentación y solapamiento de las
  instrucciones, **la segmentación es "invisible" (por ahora) al programador**.
- **Se puede usar tanto en procesadores RISC como CISC.**
- El **diseño de procesadores segmentados tiene gran dependencia del repertorio de
  instrucciones**. [Ver RISC vs CISC](risc-cisc.md).

### Comparación de los 3 tipos de riesgo

| | **Estructural** | **Dependencia de datos** | **Dependencia de control** |
|---|---|---|---|
| **Causa** | Uso simultáneo de un **recurso** (memoria, ALU, registros) | 2 o más instrucciones **comparten un dato** | La ejecución de una instrucción **depende de cómo se ejecute otra** (salto) |
| **Ejemplo del curso** | Solapamiento de F y M con memoria única | RAW entre `LW R1,100(R2)` y `ADD R3,R1,R4` | Salto condicional |
| **Solución elemental** | Dividir el recurso (**MI y MD separadas**) o **retardar** | **Retardar** la etapa D | **Retardar** 3 ciclos |

<p class="fuentes">Fuente: <code>Teorías/04 Arq clase4 Segmentación de cauce.pdf</code>, fil. 28–30, 39, 42, 43–44, 58–66.</p>

## Ejemplo del curso

El **ejemplo del curso es el nanoMIPS mismo**, desarrollado en el apartado
[El procesador de referencia](#el-procesador-de-referencia-el-nanomips) y en
[Segmentación en el nanoMIPS](#segmentacion-en-el-nanomips). Los casos concretos
que resuelve la teoría:

### Analogía de la lavandería

3 etapas (lavado 30', secado 40', despacho 20'), 4 encargues A/B/C/D:

| Modo | Tiempo total |
|---|---|
| **Secuencial** | **6 horas** |
| **Solapado** | **3 horas 30 minutos** |

Cada tarea sigue llevando 90 minutos: **la mejora es puramente por solapamiento**.

### Conteo de ciclos con y sin segmentación

- Máquina de **3 fases** (F, D, E) y **3 instrucciones**: secuencial **9 ciclos**,
  segmentado **5 ciclos**.
- Máquina de **4 fases** (F, D, E, W) y **5 instrucciones**: secuencial **20
  ciclos** (5 × 4), segmentado **8 ciclos**.
- nanoMIPS de **5 etapas** y **5 instrucciones**: la primera termina en el ciclo
  5, y **a partir de ahí se termina 1 instrucción por ciclo**. En el quinto ciclo
  hay **5 instrucciones ejecutándose simultáneamente en distintas fases**.

### Riesgos concretos que muestra la teoría

| Riesgo | Instrucciones | Resolución mostrada |
|---|---|---|
| **Estructural** | `LW R1,100(R2)` vs. `AND R9,R10,R11` | Retrasar el inicio del AND **1 ciclo de parada** |
| **Datos (RAW)** | `LW R1,100(R2)` → `ADD R3,R1,R4` | Retrasar la fase D del ADD **3 ciclos**, considerando que W de LW se hace en el **primer medio ciclo** y la lectura en el **segundo semiciclo** |
| **Control** | Salto condicional | Retrasar **3 ciclos** la próxima instrucción |

<p class="fuentes">Fuente: <code>Teorías/04 Arq clase4 Segmentación de cauce.pdf</code>, fil. 32–36, 39, 42, 50, 59–66.</p>

## Repaso de este tema

Terminaste de leer. Ahora **producí**, que es lo que se evalúa:

<ul class="pract-repaso">
  <li><a href="../../practica/conceptos/?tema=segmentacion">Armá la respuesta de Segmentación de cauce</a></li>
  <li><a href="../../practica/conceptos/?tema=segmentacion">Ordená sus secuencias</a></li>
  <li><a href="../../practica/quiz/?tema=segmentacion">Quiz conceptual</a></li>
  <li><a href="../../practica/juego/?tema=segmentacion">Contrarreloj sólo de este tema</a></li>
  <li><a href="../../practica/fichas/?tema=segmentacion">Fichas de recuperación activa</a></li>
</ul>

## Preguntas de final sobre este tema

[:material-help-box: Ver el banco de preguntas de segmentación](../finales/temas/segmentacion.md)

## Fuentes citadas

- `Teorías/04 Arq clase4 Segmentación de cauce.pdf` — 67 filminas. Fuente primaria
  del tema.

**Referencias que da la propia cátedra** (fil. 67): W. Stallings, 5.ª ed., capítulo
11; Hwang & Briggs, *Computer Architecture & Parallel Processing*, capítulo 10;
M. Pardo y A. Sacristán, *Diseño y evaluación de arquitecturas de computadoras*.

<!-- stallings:inicio segmentacion -->
<details class="st__det"><summary><strong>Dónde leer esto en Stallings</strong> <span>(1 capítulo)</span></summary><section class="st" data-tema="segmentacion"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 12</span><span class="st__ct">Estructura y funcionamiento del procesador</span><span class="st__cp">pp. 437–484</span></p><ul class="st__secs"><li><span class="st__num">12.1</span><span class="st__t">Organización del procesador</span><span class="st__p">p.&nbsp;438</span></li><li><span class="st__num">12.4</span><span class="st__t">Segmentación de instrucciones</span><span class="st__p">p.&nbsp;449</span></li></ul><p class="st__nota">12.4 es <strong>el tema entero</strong>: la estrategia de segmentación, el diagrama de tiempos y las prestaciones. El libro usa un cauce de 6 etapas (FI, DI, CO, FO, EI, WO) y no el de 5 del nanoMIPS: <strong>los nombres no coinciden con los de la clase 4</strong>, aunque la idea sí.</p></div></section></details>
<!-- stallings:fin segmentacion -->
