# Von Neumann y pila

<!-- audio:inicio von-neumann-y-pila -->
<div class="audio" data-slug="von-neumann-y-pila"><p class="audio__cab"><strong>Escuchar esta ficha</strong><span class="audio__dur">31:49</span></p><audio class="audio__el" controls preload="none" src="/final-arquitectura-de-computadoras/audio/von-neumann-y-pila.mp3"></audio><script type="application/json" class="audio__datos">{"slug": "von-neumann-y-pila", "capitulos": [{"t": 0.0, "titulo": "Von Neumann y pila"}, {"t": 41.0, "titulo": "Definición"}, {"t": 96.63, "titulo": "Desarrollo"}, {"t": 1357.65, "titulo": "Diagrama"}, {"t": 1504.61, "titulo": "Ventajas y desventajas o comparaciones"}, {"t": 1562.98, "titulo": "Ejemplo del curso"}, {"t": 1744.26, "titulo": "Repaso de este tema"}, {"t": 1749.77, "titulo": "Preguntas de final sobre este tema"}, {"t": 1756.09, "titulo": "Fuentes citadas"}], "anexo": [{"id": "ac-tabla-1", "tipo": "tabla", "cols": ["Tipo", "Ejemplo"]}, {"id": "ac-tabla-2", "tipo": "tabla", "cols": ["#", "Decisión", "Qué hay que resolver"]}, {"id": "ac-tabla-3", "tipo": "tabla", "cols": ["Formato fijo", "Formato variable"]}, {"id": "ac-tabla-4", "tipo": "tabla", "cols": ["Más referencias de direcciones", "Menos referencias de direcciones"]}, {"id": "ac-tabla-5", "tipo": "tabla", "cols": ["CISC", "RISC"]}, {"id": "ac-tabla-6", "tipo": "tabla", "cols": ["Dirección de memoria", "Big-endian", "Little-endian"]}, {"id": "ac-tabla-7", "tipo": "tabla", "cols": ["Little-endian", "Big-endian"]}, {"id": "ac-tabla-8", "tipo": "tabla", "cols": ["Tamaño del dato", "El almacenamiento es alineado si arranca en una dirección…"]}, {"id": "ac-tabla-9", "tipo": "tabla", "cols": ["Familia", "Variantes"]}, {"id": "ac-tabla-10", "tipo": "tabla", "cols": ["Modo", "Algoritmo", "Principal ventaja", "Principal desventaja"]}, {"id": "ac-listado-1", "tipo": "listado", "texto": "I0   ADD dirB, dirC, dirA, dirI3"}, {"id": "ac-listado-2", "tipo": "listado", "texto": "I0   ADD dirB, dirC, dirA"}, {"id": "ac-listado-3", "tipo": "listado", "texto": "I0   MOV dirA, dirB"}, {"id": "ac-listado-4", "tipo": "listado", "texto": "I0   LOAD  dirB"}, {"id": "ac-listado-5", "tipo": "listado", "texto": "I0   PUSH dirE"}, {"id": "ac-tabla-11", "tipo": "tabla", "cols": ["Registro", "Qué contiene", "Control de error"]}, {"id": "ac-tabla-12", "tipo": "tabla", "cols": ["Por valor", "Por referencia"]}, {"id": "ac-tabla-13", "tipo": "tabla", "cols": ["Máquina", "Formato de instrucción", "Recursos que necesita la CPU", "Instrucciones del programa"]}, {"id": "ac-tabla-14", "tipo": "tabla", "cols": ["Vía registros", "Vía memoria", "Vía pila"]}, {"id": "ac-tabla-15", "tipo": "tabla", "cols": ["Registro", "Rol en la convención", "¿Se preserva?"]}, {"id": "ac-tabla-16", "tipo": "tabla", "cols": ["Error", "Por qué está mal", "Cómo se arregla"]}, {"id": "ac-tabla-17", "tipo": "tabla", "cols": ["Operación", "Qué hace"]}]}</script><details class="audio__anexo"><summary><strong>Anexo</strong> <span>lo que el audio no puede leer (22 cosas)</span></summary><ol class="audio__lista"><li><a class="audio__nx" href="#ac-tabla-1">Tabla 1</a><span class="audio__que">Tipo · Ejemplo</span><span class="audio__donde">Ciclo de ejecución</span></li><li><a class="audio__nx" href="#ac-tabla-2">Tabla 2</a><span class="audio__que"># · Decisión · Qué hay que resolver</span><span class="audio__donde">Decisiones de diseño del repertorio de instrucciones</span></li><li><a class="audio__nx" href="#ac-tabla-3">Tabla 3</a><span class="audio__que">Formato fijo · Formato variable</span><span class="audio__donde">1) Formato de instrucción</span></li><li><a class="audio__nx" href="#ac-tabla-4">Tabla 4</a><span class="audio__que">Más referencias de direcciones · Menos referencias de direcciones</span><span class="audio__donde">1) Formato de instrucción</span></li><li><a class="audio__nx" href="#ac-tabla-5">Tabla 5</a><span class="audio__que">CISC · RISC</span><span class="audio__donde">A dónde llevan estas decisiones: CISC y RISC</span></li><li><a class="audio__nx" href="#ac-tabla-6">Tabla 6</a><span class="audio__que">Dirección de memoria · Big-endian · Little-endian</span><span class="audio__donde">Orden de los bytes: big-endian y little-endian</span></li><li><a class="audio__nx" href="#ac-tabla-7">Tabla 7</a><span class="audio__que">Little-endian · Big-endian</span><span class="audio__donde">Orden de los bytes: big-endian y little-endian</span></li><li><a class="audio__nx" href="#ac-tabla-8">Tabla 8</a><span class="audio__que">Tamaño del dato · El almacenamiento es alineado si arranca en una dirección…</span><span class="audio__donde">Alineación</span></li><li><a class="audio__nx" href="#ac-tabla-9">Tabla 9</a><span class="audio__que">Familia · Variantes</span><span class="audio__donde">Modos de direccionamiento</span></li><li><a class="audio__nx" href="#ac-tabla-10">Tabla 10</a><span class="audio__que">Modo · Algoritmo · Principal ventaja · Principal desventaja</span><span class="audio__donde">Modos de direccionamiento</span></li><li><a class="audio__nx" href="#ac-listado-1">Listado 1</a><span class="audio__que">4 líneas de código</span><span class="audio__donde">Máquinas de N direcciones</span></li><li><a class="audio__nx" href="#ac-listado-2">Listado 2</a><span class="audio__que">4 líneas de código</span><span class="audio__donde">Máquinas de N direcciones</span></li><li><a class="audio__nx" href="#ac-listado-3">Listado 3</a><span class="audio__que">5 líneas de código</span><span class="audio__donde">Máquinas de N direcciones</span></li><li><a class="audio__nx" href="#ac-listado-4">Listado 4</a><span class="audio__que">6 líneas de código</span><span class="audio__donde">Máquinas de N direcciones</span></li><li><a class="audio__nx" href="#ac-listado-5">Listado 5</a><span class="audio__que">9 líneas de código</span><span class="audio__donde">Máquinas de N direcciones</span></li><li><a class="audio__nx" href="#ac-tabla-11">Tabla 11</a><span class="audio__que">Registro · Qué contiene · Control de error</span><span class="audio__donde">Implementación de la pila</span></li><li><a class="audio__nx" href="#ac-tabla-12">Tabla 12</a><span class="audio__que">Por valor · Por referencia</span><span class="audio__donde">Pasaje de parámetros</span></li><li><a class="audio__nx" href="#ac-tabla-13">Tabla 13</a><span class="audio__que">Máquina · Formato de instrucción · Recursos que necesita la CPU · Instrucciones del programa</span><span class="audio__donde">Comparación de las máquinas de N direcciones</span></li><li><a class="audio__nx" href="#ac-tabla-14">Tabla 14</a><span class="audio__que">Vía registros · Vía memoria · Vía pila</span><span class="audio__donde">Los 3 métodos de pasaje de parámetros</span></li><li><a class="audio__nx" href="#ac-tabla-15">Tabla 15</a><span class="audio__que">Registro · Rol en la convención · ¿Se preserva?</span><span class="audio__donde">Convención de registros del MIPS</span></li><li><a class="audio__nx" href="#ac-tabla-16">Tabla 16</a><span class="audio__que">Error · Por qué está mal · Cómo se arregla</span><span class="audio__donde">Los errores típicos de convención que corrige la práctica</span></li><li><a class="audio__nx" href="#ac-tabla-17">Tabla 17</a><span class="audio__que">Operación · Qué hace</span><span class="audio__donde">PUSH y POP implementados a mano</span></li></ol></details></div>
<!-- audio:fin von-neumann-y-pila -->

!!! success "Apareció la clase 1: este tema dejó de ser el flojo"
    Durante mucho tiempo `fuentes/Teorías/` iba de la clase 02 a la 09, y pila,
    subrutinas y pasaje de parámetros se apoyaban en **resúmenes de alumnos**.
    Ya no: el material del sitio oficial trajo
    **`Arq Clase1 Repaso OC.pdf`, 131 filminas**, que cubre
    **pila** (fil. 77–86), **subrutinas** (87–96),
    **pasaje de parámetros** (97–121) y **anidamiento** (122–127).

    Todo lo de abajo sale ahora de cátedra, salvo **dos detalles que la teoría
    no menciona** y que quedan marcados donde aparecen: la palabra
    *cabecera* —la cátedra dice **tope**— y los registros de **base** y
    **límite**, de los que sólo se nombra el **SP**.

## Definición

### La arquitectura de von Neumann

**El modelo de arquitectura de von Neumann está basado en 3 subsistemas: CPU,
Memoria y E/S**, vinculados por el **bus de datos**, el **bus de direcciones** y el
**bus de control**. La CPU se compone de **ALU, Unidad de Control y registros**.

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 3.</p>

### La pila

**Una pila es un conjunto ordenado de elementos, en el que sólo uno de ellos es
accesible en un instante dado.** El punto de acceso se denomina **cabecera de la
pila**. El número de elementos de la pila, o **longitud, es variable**. **Sólo se
pueden añadir o eliminar elementos en la cabecera de la pila.** Por esta razón, una
pila también se denomina **lista último en entrar-primero en salir (LIFO, *last in
first out*)**.

Se usa **normalmente para la gestión de llamadas y retornos a/de procedimientos**.
**La pila crece desde direcciones más altas hacia más bajas.**

**El acceso se hace mediante un registro específico, el puntero de pila (SP,
*stack pointer*).**

**Sobre la pila se pueden realizar 2 operaciones básicas, inversas entre sí:**
**apilar (PUSH)** y **desapilar (POP)**.

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 77. La
noción de <em>cabecera</em>, la longitud variable y el par base/límite salen de
<code>Resumen Arquitectura (2).pdf</code>, p. 1 (<strong>resumen de alumno</strong>):
la cátedra habla de <em>tope</em> y sólo nombra el SP.</p>

## Desarrollo

### Ciclo de instrucción

**El ciclo de instrucción es la secuencia de acciones que realiza el procesador
para resolver las instrucciones.** En su forma más sencilla se descompone en
**2 acciones básicas**:

1. **Captación** de la instrucción (*ciclo de captación*).
2. **Ejecución** de la operación (*ciclo de ejecución*).

#### Ciclo de captación, paso a paso

1. La **dirección** de la instrucción a captar **se carga en el Contador de
   Programa (PC)**.
2. La **UC envía al bus de direcciones** el valor almacenado en el PC.
3. La UC **lee la instrucción desde la memoria** y la almacena en un registro
   temporal, el **Registro de Instrucción (IR)**.
4. **El PC se incrementa en 1**, preparándose para apuntar a la próxima
   instrucción.
5. La UC **decodifica** («interpreta») la instrucción captada.

#### Ciclo de ejecución

**Es muy variado según el tipo de instrucción.** Las acciones posibles son:

| Tipo | Ejemplo |
|---|---|
| **Procesador – memoria** | Transferencia de datos CPU ↔ memoria |
| **Procesador – E/S** | Transferencia de datos entre la CPU y un dispositivo de E/S |
| **Procesamiento de datos** | Operaciones aritméticas o lógicas |
| **Control** | Alteración de la secuencia de ejecución: salto, salto a subrutina |
| **Combinadas** | Cualquier mezcla de las anteriores |

#### Modelo detallado

El modelo detallado abre el ciclo en más etapas: **cálculo de la dirección de
instrucción → captación de instrucción → decodificación → cálculo de la
dirección del operando → captación de operando → operación con los datos →
cálculo de la dirección del resultado → almacenamiento del resultado**, y de ahí
vuelve a captar la siguiente.

Dos detalles que el modelo marca: puede haber **varios operandos** y **varios
resultados** —de ahí los lazos de captación y almacenamiento repetidos— y las
etapas se reparten entre **operación interna de la CPU** y **acceso de la CPU a
memoria o E/S**.

!!! tip "Dónde se conecta esto con el resto del programa"
    A este ciclo de 2 fases la clase de interrupciones le suma una **tercera
    fase de gestión de interrupciones**, y la de segmentación lo parte en las
    **5 etapas del nanoMIPS**. Es la misma idea vista con distinto detalle.
    [Ver interrupciones](interrupciones.md) · [Ver segmentación](segmentacion.md).

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 63–66.</p>

<!-- practica:inicio INL-VN-00 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-VN-00"></div>
<script type="application/json" id="in-INL-VN-00">{"items":[{"id":"INL-VN-00","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"En el ciclo de CAPTACIÓN, ¿en qué momento se incrementa el PC?","opciones":[{"texto":"Al final del ciclo de ejecución, una vez resuelta la instrucción.","explicacion":"Se incrementa dentro de la CAPTACIÓN, antes de ejecutar. Por eso un salto tiene que PISAR el PC ya incrementado."},{"texto":"Después de cargar la instrucción en el IR y antes de decodificarla.","explicacion":"Correcto. El orden es: PC al bus de direcciones, leer la instrucción al IR, incrementar el PC, y recién ahí decodificar."},{"texto":"Antes de enviar el PC al bus de direcciones.","explicacion":"Si se incrementara antes, se captaría la instrucción equivocada: se enviaría al bus una dirección adelantada."},{"texto":"No se incrementa: la UC calcula cada dirección desde cero.","explicacion":"El PC es justamente el registro que lleva la cuenta; incrementarlo es lo que hace secuencial al programa."}],"correctas":[1],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 64."},{"id":"INL-VN-00","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"¿Cuáles de estas son acciones posibles del ciclo de EJECUCIÓN?","opciones":[{"texto":"Transferencia de datos entre CPU y memoria.","explicacion":"Correcto: son las acciones procesador–memoria."},{"texto":"Operaciones aritméticas o lógicas con los datos.","explicacion":"Correcto: son las acciones de procesamiento de datos."},{"texto":"Leer la instrucción desde memoria y cargarla en el IR.","explicacion":"Eso pertenece al ciclo de CAPTACIÓN, no al de ejecución."},{"texto":"Alteración de la secuencia de ejecución, como un salto a subrutina.","explicacion":"Correcto: son las acciones de control."}],"correctas":[0,1,3],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 65."}],"temas":[]}</script>
<!-- practica:fin INL-VN-00 -->

### Decisiones de diseño del repertorio de instrucciones

**Cuando se diseña la arquitectura de un procesador son muchos los aspectos que
se tienen en cuenta.** La clase agrupa los más relevantes en **cinco decisiones**:

| # | Decisión | Qué hay que resolver |
|---|---|---|
| 1 | **Formato de instrucción** | La **estructura** que van a tener las instrucciones |
| 2 | **Tipos de datos** | Cuántos y cuáles puede soportar el procesador |
| 3 | **Repertorio de instrucciones** | Cantidad, tipos y características de las operaciones |
| 4 | **Cantidad y tipo de registros** | Tamaño, cantidad y uso |
| 5 | **Modos de direccionamiento** | Cantidad y tipos |

#### 1) Formato de instrucción

Dentro del formato hay **dos aspectos relevantes**. El primero es si el formato
es **fijo o variable**:

| | Formato fijo | Formato variable |
|---|---|---|
| **Tamaño** | El **mismo para todas** las instrucciones | **Varía** con el tipo de instrucción y el modo de direccionamiento |
| **Captación y ejecución** | Más **sencilla** | Más **compleja** |
| **Cantidad de instrucciones del programa** | **Aumenta** | **Disminuye** |

El segundo es la **cantidad de campos de direcciones**, y funciona como un
balance simétrico:

| | Más referencias de direcciones | Menos referencias de direcciones |
|---|---|---|
| **Instrucciones** | Más **complejas y largas** | Más **simples y cortas** |
| **Instrucciones por programa** | **Menos** | **Más** |
| **Captación y ejecución** | Más **lenta** | Más **rápida** |

!!! tip "Ésta es la misma tensión que resuelven las máquinas de N direcciones"
    La tabla de arriba es exactamente lo que muestra el ejercicio de
    **A = (B + C) × D / E** unas secciones más abajo: cada vez que se recorta un
    campo de dirección, el programa necesita más instrucciones y la CPU necesita
    más recursos propios (AC, TOS) para compensar.

#### 2) Tipos de datos

**Una decisión relevante es la cantidad y tipo de datos que el procesador puede
soportar.** Los más comunes:

- **Numérico:** con o sin signo, punto fijo o punto flotante, BCD, etc.
- **Carácter:** ASCII, EBCDIC, etc.
- **Datos lógicos:** manipulación de bits.

#### 3) Repertorio de instrucciones

Se consideran **de manera prioritaria** la **cantidad** de instrucciones
(operaciones), los **tipos** y las **características** (sencillas, complejas,
etc.). El detalle de los tipos está en la sección siguiente.

#### 4) Administración y uso de registros

**Los registros disponibles en un procesador son un recurso escaso y tienen un
fuerte impacto en la velocidad de ejecución de los programas**, así que deben
diseñarse de forma sumamente cuidadosa. En particular:

- **Tamaño y cantidad** de registros.
- **Tipos de registros:** cómo va a ser el uso y a qué instrucciones se aplican.

#### 5) Modos de direccionamiento

Las decisiones se orientan a la **cantidad** de modos y a los **tipos**. Se
desarrollan más abajo.

#### A dónde llevan estas decisiones: CISC y RISC

**Los diseños de las arquitecturas de procesadores se han orientado hacia 2
estrategias:** *aumentar la complejidad y prestaciones del procesador*, o
*simplificar y optimizar*. El primer camino conduce a los **CISC** (Computadores
de Conjunto Complejo de Instrucciones); el segundo, a los **RISC** (Computadores
de Repertorio de Instrucciones Reducido).

| | CISC | RISC |
|---|---|---|
| **Repertorio** | Muy **amplio** | **Simplificado** |
| **Modos de direccionamiento** | **Muchos** | **Pocos** |
| **Formato de instrucción** | **Variable** | **Fijo** |

Las tres filas son, una a una, las decisiones de diseño de arriba resueltas en
sentido opuesto. [Ver la ficha de RISC vs. CISC](risc-cisc.md), donde este cuadro
se desarrolla con las características completas.

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 32–40.</p>

<!-- practica:inicio INL-VN-03 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-VN-03"></div>
<script type="application/json" id="in-INL-VN-03">{"items":[{"id":"INL-VN-03","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"El formato de instrucción FIJO, comparado con el variable, ¿qué produce?","opciones":[{"texto":"Captación y ejecución más sencillas.","explicacion":"Correcto. Es la ventaja del formato fijo: todas las instrucciones miden lo mismo."},{"texto":"Menos instrucciones en los programas.","explicacion":"Al revés: el formato fijo AUMENTA la cantidad de instrucciones. Achicar el programa es la ventaja del variable."},{"texto":"Longitud que varía con el modo de direccionamiento.","explicacion":"Ésa es la definición del formato VARIABLE, no del fijo."},{"texto":"Más cantidad de instrucciones en los programas.","explicacion":"Correcto, y es el precio del formato fijo: se gana en simplicidad y se paga en tamaño del programa."}],"correctas":[0,3],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 33."},{"id":"INL-VN-03","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"Si el formato usa MÁS campos de direcciones, ¿qué pasa?","opciones":[{"texto":"Las instrucciones son más simples y cortas.","explicacion":"Eso es lo que pasa con MENOS referencias de direcciones."},{"texto":"Hacen falta más instrucciones por programa.","explicacion":"Al revés: con más campos de dirección hacen falta MENOS instrucciones. Es lo que muestra la máquina de 4 direcciones."},{"texto":"Las instrucciones son más complejas y largas, y su captación y ejecución más lenta.","explicacion":"Correcto. Es el balance completo: menos instrucciones por programa, pero cada una más cara."},{"texto":"La captación y la ejecución se hacen más rápidas.","explicacion":"Se hacen más LENTAS. La velocidad por instrucción es la ventaja de tener pocos campos."}],"correctas":[2],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 34."}],"temas":[]}</script>
<!-- practica:fin INL-VN-03 -->

### Técnicas de almacenamiento

**Las técnicas de almacenamiento se refieren a la forma en que los datos se
guardan en memoria, particularmente en los casos en que ocupan más de una palabra
de memoria.** Hay **dos aspectos**: el **orden de los bytes** y la **alineación**.

#### Orden de los bytes: big-endian y little-endian

El ejemplo de la clase: un dato de **32 bits (4 bytes)**, `98765432H`, en una
memoria organizada en **palabras de 8 bits (1 byte por palabra)**.

- **Big-endian:** el byte **más significativo** se almacena en la dirección con
  **valor numérico más bajo** (la dirección más baja).
- **Little-endian:** el byte **más significativo** se almacena en la dirección con
  **valor numérico más alto** (la dirección más alta).

| Dirección de memoria | Big-endian | Little-endian |
|---|---|---|
| `xxx00` | `98` | `32` |
| `xxx01` | `76` | `54` |
| `xxx02` | `54` | `76` |
| `xxx03` | `32` | `98` |

**Ejemplos de procesadores:**

| Little-endian | Big-endian |
|---|---|
| Intel 80x86 | IBM S/370 |
| Pentium | Motorola 680x0 (antiguos procesadores de las Mac) |
| VAX | La mayoría de los procesadores RISC |

!!! warning "Las 2 formas de almacenamiento son incompatibles entre sí"
    Es la frase textual de la filmina, y es el punto que hay que escribir si el
    enunciado pregunta por qué importa el orden de los bytes.

!!! tip "Los mismos dos bandos que en el manejo del SP"
    Intel de un lado y Motorola del otro es el mismo corte de la comparación
    **i80x86 vs. M68xxx** que aparece más abajo con el puntero de pila. La
    cátedra usa las dos familias como ejemplo en los dos casos.

#### Alineación

El otro aspecto son **las direcciones de memoria donde se guardan los datos**,
otra vez en el caso de datos que ocupan más de una palabra:

- **Alineados:** un dato de `n` bytes empieza en una dirección de memoria
  **múltiplo de 2^m^, donde m = log₂n, con n > 1**. En otras palabras, **los `m`
  bits menos significativos son 0**.
- **No alineados:** si no cumple la condición anterior.

En la práctica, eso se traduce en:

| Tamaño del dato | El almacenamiento es alineado si arranca en una dirección… |
|---|---|
| 2 bytes | múltiplo de **2** |
| 4 bytes | múltiplo de **4** |
| 8 bytes | múltiplo de **8** |

**Algunos procesadores permiten únicamente acceso alineado. Otros admiten ambos
tipos de accesos.** Y el dato que conviene tener escrito: **en general, los
accesos no alineados son más lentos que los alineados.**

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 41–48.</p>

<!-- practica:inicio INL-VN-04 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-VN-04"></div>
<script type="application/json" id="in-INL-VN-04">{"items":[{"id":"INL-VN-04","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"Un dato de 4 bytes 98765432H se guarda desde la dirección xxx00. En BIG-ENDIAN, ¿qué hay en xxx00?","opciones":[{"texto":"32, porque es el byte con el que termina el número.","explicacion":"Ése es el resultado en LITTLE-endian: el byte más significativo queda en la dirección MÁS ALTA."},{"texto":"98, porque es el byte más significativo.","explicacion":"Correcto. Big-endian pone el byte más significativo en la dirección de valor numérico más bajo."},{"texto":"54, porque el orden se invierte de a pares.","explicacion":"No hay ningún intercambio de a pares: se invierte el orden de los 4 bytes completos o no se invierte nada."},{"texto":"Depende de si el acceso está alineado o no.","explicacion":"La alineación es el OTRO aspecto del almacenamiento, y es independiente del orden de los bytes."}],"correctas":[1],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 42–44."},{"id":"INL-VN-04","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"¿Cuáles de estas afirmaciones sobre alineación son correctas?","opciones":[{"texto":"Un dato de 8 bytes está alineado si arranca en una dirección múltiplo de 8.","explicacion":"Correcto. Y de 4 bytes, múltiplo de 4; de 2 bytes, múltiplo de 2."},{"texto":"Todos los procesadores admiten los dos tipos de acceso.","explicacion":"Algunos permiten únicamente acceso alineado. Otros admiten ambos."},{"texto":"En general los accesos no alineados son más lentos que los alineados.","explicacion":"Correcto, y es la razón práctica por la que la alineación importa."},{"texto":"Un dato alineado tiene sus bits más significativos en 0.","explicacion":"Son los m bits MENOS significativos de la DIRECCIÓN los que están en 0, no los bits del dato."}],"correctas":[0,2],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 46, 48."}],"temas":[]}</script>
<!-- practica:fin INL-VN-04 -->

### Tipos de instrucciones del repertorio

**Los tipos de instrucciones más comunes** que se pueden encontrar en el
repertorio de un procesador pertenecen a alguna de estas **siete categorías**:

=== "Transferencia de datos"

    **Son las más típicas.** En general se requiere especificar:

    - **Ubicación del operando fuente** (usando alguno de los modos de
      direccionamiento).
    - **Ubicación del operando destino** (usando alguno de los modos de
      direccionamiento).
    - **Tamaño de los datos** a ser transferidos.

    En Assembly los mnemónicos pueden ser **diferentes para cada instrucción**
    —`TFR` Reg-Reg, `LOAD` Reg-Mem, `STORE` Mem-Reg— o **uno solo con distintos
    formatos**: `MOV destino, fuente`.

=== "Aritméticas"

    **También muy comunes.** Las típicas: `Add`, `Substract` [sic], `Multiply` y
    `Divide`. **Un aspecto importante es el tipo de dato que pueden manejar:**
    enteros con o sin signo, punto flotante, etc.

    Otras: `Increment` / `Decrement` (operando ±1), `Negate` (cambia el signo, en
    Ca2), `Absolute` (valor absoluto) y `Shift left/right` (desplaza los bits un
    lugar a izquierda o derecha).

=== "Lógicas y de rotación"

    **Realizan operaciones que manipulan bits individualmente o en conjunto.**
    Las más comunes son las booleanas: `AND`, `OR`, `XOR`, `NOT`.

    Las de rotación y desplazamiento: `Rotate` (rota a izq./der.), `Rotate
    through carry` (rota a través del *carry*) y `Shift` (desplaza a izq./der.).

=== "Conversión"

    **Son instrucciones poco comunes**, orientadas a **cambiar formatos de
    datos**. Ejemplos: conversión de binario a decimal, conversión de EBCDIC a
    ASCII.

=== "Entrada/Salida"

    **Algunos procesadores tienen instrucciones específicas de E/S** —`IN`,
    `OUT`—, típicamente **pocas y con acciones específicas**. **Los que no las
    tienen usan las mismas instrucciones de movimiento de datos con la memoria**
    para realizar las transferencias.

    **Si dispone de instrucciones específicas de E/S, se requiere un espacio de
    direccionamiento separado para E/S y memoria** (típicamente en la familia
    Intel 80x86).

    !!! tip "Esto es E/S aislada vs. E/S mapeada en memoria"
        La decisión de esta filmina es la misma que la clase 3 desarrolla como
        las dos formas de direccionar los módulos de E/S.
        [Ver entrada/salida](entrada-salida.md).

=== "Control de flujo"

    **Son instrucciones que pueden modificar el valor contenido en el registro
    PC.** Las más comunes:

    - **Salto incondicional:** `JMP destino`
    - **Salto condicional:** `JZ destino`
    - **Salto con retorno (llamada a subrutina):** `CALL subrut`
    - **Retorno de subrutina:** `RET`
    - **Interrupción por software**

=== "Control del sistema"

    **Modifican algún estado de operación de la CPU.** Las más comunes:

    - **Habilitación o inhibición de interrupciones**
    - **Modo de operación:** supervisor / usuario
    - **`Halt`:** suspensión de actividades

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 49–56.</p>

<!-- practica:inicio INL-VN-05 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-VN-05"></div>
<script type="application/json" id="in-INL-VN-05">{"items":[{"id":"INL-VN-05","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"Un procesador tiene instrucciones específicas de E/S (IN, OUT). ¿Qué implica?","opciones":[{"texto":"Que no puede usar instrucciones de movimiento de datos con la memoria.","explicacion":"Puede tener las dos cosas. Lo que dice la filmina es que los que NO tienen instrucciones específicas usan las de movimiento de datos."},{"texto":"Que se requiere un espacio de direccionamiento separado para E/S y memoria.","explicacion":"Correcto, y es lo típico de la familia Intel 80x86. Es la misma decisión que la clase 3 llama E/S aislada."},{"texto":"Que los módulos de E/S se direccionan como si fueran posiciones de memoria.","explicacion":"Eso es lo contrario: es el caso de los procesadores SIN instrucciones específicas de E/S."},{"texto":"Que las transferencias son por DMA.","explicacion":"El modo de gestión de la transferencia es independiente de cómo se direcciona el módulo."}],"correctas":[1],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 54."}],"temas":[]}</script>
<!-- practica:fin INL-VN-05 -->

### Modos de direccionamiento

**Los modos de direccionamiento son las diferentes formas de especificar el lugar
donde reside un operando, donde se va a guardar el resultado, o donde buscar la
próxima instrucción a ejecutar.**

**En general, los procesadores disponen de una variedad más o menos amplia de
modos de direccionamiento.** Los que la cátedra enumera como **más típicos**:

| Familia | Variantes |
|---|---|
| **Inmediato** | — |
| **Directo** | a **memoria** (*«absoluto»*), a **registro** |
| **Indirecto** | a **memoria** (**en desuso**), **con registro** |
| **Base** | **base**, **base indexado** |
| **Relativo al PC** | — |
| **Pila** | (o **relativo al SP**) |

De éstos, la clase esquematiza cuatro: **inmediato** (fil. 59), **directo a
memoria o absoluto** (fil. 60), **directo a registro** (fil. 61) e **indirecto
con desplazamiento —base con desplazamiento—** (fil. 62). Los cuatro esquemas
parten del **COP (código de operación)** más los campos de dirección que cada
modo necesita.

!!! note "Esas cuatro filminas son sólo el esquema"
    Las fil. 59–62 son **dibujos sin texto descriptivo**: muestran el formato de
    la instrucción y las flechas hacia memoria o registros, pero no desarrollan
    en palabras cómo se calcula la dirección efectiva en cada caso. Por eso el
    desarrollo de abajo viene del libro.

!!! warning "Esto sale del libro, no de las filminas"
    Stallings es el **texto base declarado por la cátedra**, pero **no es lo que
    se dio en clase**. Se usa acá porque las filminas nombran los modos y
    esquematizan cuatro, sin desarrollar el cálculo de la dirección efectiva. Si
    esto cae en el final, **la enumeración de arriba es la de cátedra**; lo de
    abajo la completa.

    **Notación del libro:** `A` = contenido de un campo de dirección de la
    instrucción · `R` = contenido de un campo de dirección que referencia a un
    registro · `EA` = dirección efectiva (real) de la posición que contiene el
    operando · `(X)` = contenido de la posición de memoria o del registro `X`.

| Modo | Algoritmo | Principal ventaja | Principal desventaja |
|---|---|---|---|
| **Inmediato** | Operando = `A` | No referencia a memoria | Operando de magnitud limitada |
| **Directo** | `EA = A` | Es sencillo | Espacio de direcciones limitado |
| **Indirecto** | `EA = (A)` | Espacio de direcciones grande | Referencias a memoria múltiples |
| **Registro** | `EA = R` | No referencia a memoria | Número limitado de registros |
| **Indirecto con registro** | `EA = (R)` | Espacio de direcciones grande | Referencia extra a memoria |
| **Con desplazamiento** | `EA = A + (R)` | Flexibilidad | Complejidad |
| **Pila** | `EA` = cabecera de la pila | No referencia a memoria | Aplicabilidad limitada |

Qué hace cada uno:

- **Inmediato.** *La forma más sencilla de direccionamiento:* **el operando está
  en realidad presente en la propia instrucción.** Sirve para definir constantes
  o fijar valores iniciales de variables. **Una vez captada la instrucción no se
  requiere una referencia a memoria para obtener el operando**, con lo que se
  ahorra un ciclo de memoria o de caché. La desventaja: **el tamaño del número
  está restringido a la longitud del campo de direcciones**, que suele ser
  pequeño comparado con la longitud de palabra.
- **Directo.** **El campo de direcciones contiene la dirección efectiva del
  operando.** Sólo requiere una referencia a memoria y **no necesita ningún
  cálculo especial**; la limitación obvia es que **proporciona un espacio de
  direcciones restringido**.
- **Indirecto.** **El campo de direcciones referencia la dirección de una palabra
  de memoria, la cual contiene la dirección completa del operando.** Resuelve el
  problema del directo, a costa de **dos referencias a memoria** para captar el
  operando: una para captar su dirección y otra para obtener su valor.
- **De registros.** **Es similar al directo: la única diferencia es que el campo
  de direcciones referencia un registro en lugar de una dirección de memoria
  principal.** Ventajas: **sólo es necesario un campo pequeño de direcciones** y
  **no se requieren referencias a memoria**, que es mucho más lenta que un
  registro interno del procesador. Desventaja: **el espacio de direcciones está
  muy limitado.**
- **Indirecto con registro.** **Análogo al indirecto, pero el campo de
  direcciones referencia un registro que contiene la dirección.** Tiene
  básicamente las mismas ventajas y limitaciones que el indirecto, y **emplea una
  referencia menos a memoria**.
- **Con desplazamiento.** **Combina las posibilidades del directo y del indirecto
  con registro.** Requiere **dos campos de direcciones**, al menos uno explícito:
  el valor de uno (`A`) se usa directamente, y el otro —o una referencia
  implícita definida por el código de operación— referencia un registro cuyo
  contenido se suma a `A`. Tres usos comunes:
    - **Relativo (o relativo al PC):** el registro referenciado implícitamente es
      el **PC**, así que **la dirección efectiva es un desplazamiento relativo a
      la dirección de la instrucción** actual. Aprovecha la **localidad**: si las
      referencias caen cerca de la instrucción en ejecución, se ahorran bits de
      dirección.
    - **Con registro base:** **el registro referenciado contiene una dirección de
      memoria y el campo de dirección contiene un desplazamiento** desde ella.
    - **Indexado:** **justo el opuesto** —el campo de dirección referencia una
      dirección de memoria y **el registro contiene el desplazamiento**—. Es el
      mecanismo eficiente para **operaciones iterativas**: se recorre una lista
      desde `A` incrementando el **registro índice** tras cada operación.
- **De pila.** **Es una forma de direccionamiento implícito:** las instrucciones
  máquina **no necesitan incluir una referencia a memoria**, operan implícitamente
  con la **cabecera de la pila**. Como el puntero de pila se mantiene en un
  registro, **las referencias a posiciones de la pila en memoria son, de hecho,
  direcciones de acceso indirecto con registro**.

!!! note "Dos nombres para lo mismo"
    Lo que la cátedra llama **base** y **base indexado**, el libro lo agrupa como
    **direccionamiento con desplazamiento** y lo abre en *relativo*, *con registro
    base* e *indexado*. La propia fil. 62 usa los dos nombres a la vez:
    *«Indirecto con desplazamiento (Base con desplazamiento)»*.

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 58–62 (definición, enumeración y los 4 esquemas). El desarrollo de cada modo y la tabla de ventajas y desventajas: <code>Libro/Stallings - Organizacion y Arquitectura de Computadores - 7ma ed.pdf</code>, p. 408–415 (Figura 11.1 y Tabla 11.1 en p. 409–410).</p>

<!-- practica:inicio INL-VN-06 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-VN-06"></div>
<script type="application/json" id="in-INL-VN-06">{"items":[{"id":"INL-VN-06","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"¿Qué especifica un modo de direccionamiento, según la cátedra?","opciones":[{"texto":"Dónde reside un operando.","explicacion":"Correcto: es el primero de los tres lugares que enumera la filmina."},{"texto":"Cuántos ciclos de reloj tarda la instrucción.","explicacion":"El modo influye en el costo, pero la definición no habla de ciclos: habla de dónde están las cosas."},{"texto":"Dónde se va a guardar el resultado.","explicacion":"Correcto: el modo también se aplica al destino, no sólo a la fuente."},{"texto":"Dónde buscar la próxima instrucción a ejecutar.","explicacion":"Correcto, y es el que suele olvidarse. Por eso el relativo al PC es un modo de direccionamiento."}],"correctas":[0,2,3],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 58."},{"id":"INL-VN-06","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"¿Cuál es la diferencia entre INDIRECTO e INDIRECTO CON REGISTRO?","opciones":[{"texto":"El indirecto con registro no necesita calcular la dirección efectiva.","explicacion":"Los dos la calculan; la diferencia está en dónde buscan la dirección."},{"texto":"El indirecto sirve para constantes y el indirecto con registro para variables.","explicacion":"Las constantes son el caso del INMEDIATO, donde el operando viene dentro de la instrucción."},{"texto":"En uno el campo referencia una posición de memoria que contiene la dirección; en el otro, un registro que la contiene.","explicacion":"Correcto: EA = (A) contra EA = (R). Por eso el indirecto con registro usa una referencia menos a memoria."},{"texto":"El indirecto con registro tiene un espacio de direcciones más chico.","explicacion":"Los dos ganan espacio de direcciones grande, que es justamente el problema que vienen a resolver."}],"correctas":[2],"fuente":"Libro/Stallings - Organizacion y Arquitectura de Computadores - 7ma ed.pdf, p. 411–413."}],"temas":[]}</script>
<!-- practica:fin INL-VN-06 -->

### Máquinas de N direcciones

**Ésta sí es fuente de cátedra.** El anexo de la clase 01 resuelve la **misma
expresión** —**A = (B + C) × D / E**— en máquinas con **4, 3, 2, 1 y 0
direcciones**, mostrando cómo **cada reducción del formato de instrucción exige
agregar recursos a la CPU**.

=== "4 direcciones"

    **Formato:** `COD OP | dirOP1 | dirOP2 | dirRES | dirProxInstr`

    ```
    I0   ADD dirB, dirC, dirA, dirI3
    I1   HALT
    I2   DIV dirA, dirE, dirA, dirI1
    I3   MUL dirA, dirD, dirA, dirI2
    ```

    **Cada instrucción indica explícitamente dónde está la siguiente**, por eso el
    programa **no está en orden secuencial** en memoria.

=== "3 direcciones"

    **Formato:** `COD OP | dirOP1 | dirOP2 | dirRES`

    > **La CPU necesita registro PC para ejecución secuencial.**

    ```
    I0   ADD dirB, dirC, dirA
    I1   MUL dirA, dirD, dirA
    I2   DIV dirA, dirE, dirA
    I3   HALT
    ```

=== "2 direcciones"

    **Formato:** `COD OP | dirOP1/dirRES | dirOP2` — **el primer operando es
    también el destino**.

    > **CPU con registro PC y nuevas operaciones.**

    ```
    I0   MOV dirA, dirB
    I1   ADD dirA, dirC
    I2   MUL dirA, dirD
    I4   DIV dirA, dirE
    I5   HALT
    ```

=== "1 dirección"

    **Formato:** `COD OP | dirOP2`

    > **CPU con registro PC y registro Acumulador, y nuevas operaciones.**

    ```
    I0   LOAD  dirB
    I1   ADD   dirC
    I2   MUL   dirD
    I4   DIV   dirE
    I5   STORE dirA
    I6   HALT
    ```

=== "0 direcciones"

    **Formato:** `COD OP` — **sin ningún operando explícito**.

    > **CPU con registro PC, Pila y nuevas operaciones.**

    ```
    I0   PUSH dirE
    I1   PUSH dirD
    I2   PUSH dirC
    I3   PUSH dirB
    I4   ADD
    I5   MUL
    I6   DIV
    I7   POP  dirA
    I8   HALT
    ```

    **Éste es el punto donde aparece la pila:** las operaciones aritméticas no
    nombran operandos porque **los toman implícitamente de la cabecera de la
    pila**.

<p class="fuentes">Fuente: <code>Teorías/1 anexo clase 01 sobre maq_de_Ndir.pdf</code>, fil. 1–5.</p>

<!-- practica:inicio INL-VN-01 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-VN-01"></div>
<script type="application/json" id="in-INL-VN-01">{"items":[{"id":"INL-VN-01","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"Al reducir el número de direcciones del formato, ¿qué pasa con la CPU?","opciones":[{"texto":"Se simplifica: menos direcciones, menos hardware.","explicacion":"Es la intuición equivocada. La instrucción se achica, pero el trabajo se muda a la CPU."},{"texto":"Hay que agregarle recursos: PC, acumulador, pila.","explicacion":"Correcto. Es la idea central del anexo: cada reducción del formato exige recursos nuevos en la CPU."},{"texto":"No cambia nada: es sólo una convención de codificación.","explicacion":"Cambia el programa entero, y en la de 4 direcciones ni siquiera es secuencial."}],"correctas":[1],"fuente":"1 anexo clase 01 sobre maq_de_Ndir.pdf, fil. 1–5."},{"id":"INL-VN-01","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"¿En cuál aparece la pila?","opciones":[{"texto":"En la de 3 direcciones.","explicacion":"Ahí aparece el PC y el programa pasa a ser secuencial."},{"texto":"En la de 2 direcciones.","explicacion":"Ahí el resultado pisa uno de los operandos."},{"texto":"En la de 1 dirección.","explicacion":"Ahí aparece el acumulador."},{"texto":"En la de 0 direcciones.","explicacion":"Correcto. El programa se resuelve con PUSH, las operaciones sin operandos y POP."}],"correctas":[3],"fuente":"1 anexo clase 01 sobre maq_de_Ndir.pdf, fil. 5."}],"temas":[]}</script>
<!-- practica:fin INL-VN-01 -->

### Operaciones sobre la pila

- **PUSH (apilar):** añade un nuevo elemento en la cabecera de la pila.
- **POP (desapilar):** elimina el elemento de la cabecera de la pila.

En ambos casos **la cabecera experimenta el cambio apropiado**.

- **Operación unaria:** realiza una operación con **el elemento de la cabecera** de
  la pila. **Sustituye el elemento de la cabecera con el resultado.**
- **Operación binaria:** realiza una operación con **dos elementos de la
  cabecera**. **Elimina de la pila dichos elementos y pone el resultado de la
  operación en la cabecera.**

### Implementación de la pila

**La implementación de una pila depende en parte de sus usos potenciales:**

- **Si se desean ejecutar operaciones con la pila disponibles para el
  programador**, el repertorio de instrucciones dispondrá de **operaciones
  orientadas al manejo de la pila** —PUSH, POP y operaciones que utilicen uno o
  dos elementos de la cabecera como operandos—. **Ya que todas estas operaciones
  hacen referencia a una misma posición, la cabecera de la pila, la dirección del
  operando u operandos está implícita y no necesita incluirse en la instrucción:
  son instrucciones con 0 direcciones.**
- **Si el mecanismo de pila va a ser utilizado sólo por la CPU** —con usos tales
  como el manejo de procedimientos—, **en el repertorio de instrucciones no se
  contemplarían instrucciones orientadas al uso de la pila**.

**En cualquier caso**, la implementación requiere que exista **un cierto conjunto
de posiciones** para almacenar los elementos. **En memoria principal (o virtual) se
reserva un bloque de posiciones contiguas para la pila.** La mayor parte del tiempo
el bloque está **parcialmente lleno**, y el resto está disponible **para que crezca
la pila**.

**Para un funcionamiento correcto se necesitan 3 direcciones, normalmente
memorizadas en registros de la CPU:**

| Registro | Qué contiene | Control de error |
|---|---|---|
| **Puntero de pila** (*stack pointer*, SP) | **La dirección del tope o cabecera de la pila.** Si se añade o elimina un elemento, **el puntero se incrementa o decrementa** para que contenga la dirección de la nueva cabecera | — |
| **Base de la pila** | **La dirección base del bloque reservado** para la pila | **Si se intenta un POP cuando la pila está vacía, se informa de un error** |
| **Límite de la pila** | **La dirección del otro extremo del bloque reservado** | **Si se intenta un PUSH cuando el bloque está utilizado en su totalidad, se informa de un error** |

**Tradicionalmente, en la mayoría de las máquinas actuales la base de la pila
coincide con la dirección más alta del bloque reservado, mientras que el límite se
corresponde con la posición más baja. Por lo tanto la pila crece desde direcciones
más altas hacia direcciones más bajas.** Para **acelerar las operaciones**, también
**los dos elementos de la cabecera se almacenan a menudo en registros**.

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 77–78 (operaciones y movimiento de datos). El bloque reservado y los registros de <strong>base</strong> y <strong>límite</strong> salen de <code>Resumen Arquitectura (2).pdf</code>, p. 1 (<strong>resumen de alumno</strong>): la cátedra no los desarrolla.</p>

### Cómo actualiza el SP cada familia de procesadores

El orden de las 2 acciones, el intercambio de la fil. 84 y el CALL, animados.
Es la forma más barata de no confundir Intel con Motorola en el examen:

<motor-leccion escena="pila-subrutinas" paso-a-paso></motor-leccion>

**No todos los procesadores manejan la pila igual.** La cátedra compara dos
familias, y la diferencia está en **el orden de las 2 acciones** y en **a dónde
queda apuntando el SP**.

=== "Intel i80x86"

    **PUSH:** 1.º **decrementar** el SP · 2.º **guardar** el dato en el tope.

    **POP:** 1.º **extraer** el dato del tope · 2.º **incrementar** el SP.

    **El SP queda apuntando a la dirección del último dato guardado** (el tope
    de la pila). Tras un POP, el dato extraído **permanece en memoria pero ya no
    forma parte de la pila**: es una copia no válida.

=== "Motorola M68xxx"

    **PUSH:** 1.º **guardar** el dato · 2.º **decrementar** el SP.

    **POP:** 1.º **incrementar** el SP · 2.º **extraer** el dato.

    **El SP apunta siempre a la primera posición libre**, por encima del tope de
    la pila.

**Lo que NO cambia entre las dos familias:**

- Los datos **se almacenan en posiciones decrecientes de memoria**: la pila
  **crece hacia direcciones inferiores**.
- **PUSH y POP son exactamente inversas entre sí.**

!!! tip "Por qué conviene saber esta diferencia"
    Todos los ejemplos del curso usan **MSX88**, que es i80x86: ahí el SP apunta
    al último dato entrado. Si en el examen te piden dibujar la pila, ése es el
    convenio a usar —pero saber que existe el otro muestra que entendiste que es
    una **decisión de diseño**, no una ley.

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 79–82.</p>

### Subrutinas

**Una subrutina es una sección de código que recibe el control en un punto de
entrada y lo devuelve en un punto de salida.** Es un **programa auto-contenido que
puede invocarse desde cualquier punto de un programa mediante la instrucción
CALL**.

**El objetivo** de la subrutina es **realizar una tarea definida**, para lo cual se
le transfiere el control (procedimiento). **Una vez finalizada la tarea lo devuelve
al programa que la invocó, en el punto donde fue invocada.**

**Ventajas:**

- **Economía de programa:** el código puede ser usado varias veces.
- **Modularización:** se puede subdividir el programa en **unidades pequeñas, más
  fácilmente verificables**.
- Para realizar su trabajo, **se requiere pasar parámetros** entre el programa que
  invoca y la subrutina invocada.

**Funcionamiento del llamado y retorno:**

1. **El programa invoca a una subrutina con la instrucción CALL.** Al invocarla le
   transfiere el control: **el PC se carga con la dirección de comienzo de la
   subrutina** y la CPU comienza a ejecutar sus instrucciones.
2. **Cuando la subrutina completa su tarea, la última instrucción que ejecuta es
   RET.** En ese momento **el PC se carga con la dirección de la instrucción
   siguiente al CALL** en el programa principal. **Para poder recuperar dicha
   dirección, debimos haberla guardado previamente en la pila.**

**Anidamiento de subrutinas.** **Una subrutina puede invocar a otra subrutina.**
**Cada subrutina tiene asociado su propio espacio de memoria en la pila.** Depende
del espacio de memoria de cada una, **siendo casi infinita la cantidad de
anidamientos**. **Cuando se termina una subrutina se devuelve el control a la
subrutina que la invocó.**

### Pasaje de parámetros

**A nivel de arquitectura de computadoras, los métodos de paso de argumentos se
simplifican en dos:**

| | **Por valor** | **Por referencia** |
|---|---|---|
| **Qué se pasa** | **El valor de una variable** a un procedimiento | **La dirección de memoria del argumento, y no su valor** |
| **Consecuencia** | Son considerados **parámetros de entrada**; independientemente del uso de este valor por parte del procedimiento, **éste no puede ser modificado** | **Permite que los procedimientos realicen cambios al valor original de la variable** |

**Existen 3 métodos para pasar parámetros a subrutinas:**

=== "Vía registros"

    - Los parámetros se pasan **a través de los registros de la CPU**.
    - **Método sencillo**, pero **limitado por el número de registros
      disponibles**: *el número de registros es la principal limitación*.
    - **Dado que se van a modificar los contenidos de los registros, es importante
      documentar los registros a usar.**

=== "Vía memoria"

    - Los parámetros se transfieren **a través de un área definida de memoria
      (RAM)**.
    - **Difícil de estandarizar**, debido a las dificultades en asignar un área de
      memoria.

=== "Vía pila (stack)"

    - Los datos **se pasan a través de la pila**.
    - **Es el método más ampliamente usado.** *El verdadero "pasaje de
      parámetros".*
    - **La principal ventaja es que es independiente de la memoria y de los
      registros.**
    - **Los registros no tienen que ser modificados en las subrutinas.**
    - **Hay que comprender bien cómo funciona porque la pila es usada por el
      usuario** —en la invocación y en la subrutina— **y por el sistema** —cuando
      salva la dirección de retorno en el CALL, o en las interrupciones—.
    - **En x86, SP apunta al último lugar usado.**

**Principales funciones de la pila:**

- **Pasaje de parámetros** entre el programa principal y una, o varias,
  subrutinas:
    - **Por VALOR:** apilando **registros que contienen los datos**.
    - **Por REFERENCIA:** apilando **las direcciones efectivas de los datos**.
- **Guardar el contexto del procesador:**
    - **Guardar el PC**, que contiene la dirección de la próxima instrucción a
      ejecutar.
    - **Guardar el estado del procesador** en ese momento (flags).

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 87–96 (subrutinas), fil. 97–99 (los 3 métodos de pasaje), fil. 100–121 (el ejemplo desarrollado) y fil. 122–127 (anidamiento).</p>

<!-- practica:inicio INL-VN-02 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-VN-02"></div>
<script type="application/json" id="in-INL-VN-02">{"items":[{"id":"INL-VN-02","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"¿Cuál es la ventaja principal del pasaje por pila?","opciones":[{"texto":"Que es más rápido que por registros.","explicacion":"Es más lento: los registros están en la CPU y la pila en memoria."},{"texto":"Que permite pasar por referencia, cosa imposible por registros.","explicacion":"Por registros también se puede pasar una dirección."},{"texto":"Que es independiente de la memoria y de los registros, y no obliga a modificarlos.","explicacion":"Correcto. Por eso es el método más usado, el «verdadero» pasaje de parámetros."},{"texto":"Que evita tener que guardar la dirección de retorno.","explicacion":"Al contrario: la dirección de retorno también va a la pila."}],"correctas":[2],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 97–99."}],"temas":[]}</script>
<!-- practica:fin INL-VN-02 -->

### La pila en el resto del programa

**Éstos sí son puntos de teoría de cátedra**, y son la manera más segura de
apoyarse en la pila en un final:

**En interrupciones.** La CPU **salva todo o parte del estado del proceso
—al menos el PC y el PSW— típicamente en la pila del sistema**, y la instrucción de
retorno **desapila exactamente lo apilado**. En el MSX88, **`IRET` extrae 6 bytes
de la pila: 4 para la dirección de retorno y 2 para el registro de estado**.
`IRET` es similar a `RET` **por utilizar la pila**, pero **recupera además una
copia del registro de estado**.
[Ver interrupciones](interrupciones.md).

**En RISC — la alternativa a la pila.** *El MIPS no tiene pila de hardware:
almacena la dirección de retorno siempre en R31.* El salto a subrutina es
`JAL dir-de-salto` (R31 = PC; J dir-de-salto) y el retorno `JR R31`. En la
convención de nombres del MIPS, **`$29` es `sp`, el puntero de pila**.
[Ver RISC vs CISC](risc-cisc.md).

**En RISC — la ventana de registros.** Los estudios que dan origen al enfoque RISC
muestran que **los llamados y retornos de subrutina son los que más tiempo
consumen**, y que **cada llamada recibe y pasa pocos argumentos** (> 98 % pasa
menos de 6 datos) con **nivel de anidamiento menor a 7**. La **ventana de
registros** es la solución de hardware al pasaje de parámetros: **superponer los
registros de argumentos a pasar de la subrutina j con los de parámetros recibidos
de la j+1**.
[Ver RISC vs CISC](risc-cisc.md#la-ventana-de-registros).

**En multithreading.** Cada hebra **tiene su propio contexto de procesador
—incluidos PC y SP— y área de datos para su pila (*stack*)**.
[Ver paralelismo](paralelismo.md).

<p class="fuentes">Fuente: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 5–7, 26; <code>Teorías/2 anexo clase 02 ejer_int_en _MSX88.pdf</code>, fil. 14; <code>Teorías/6 anexo clase 06 sobre_winmips.pdf</code>, fil. 22, 26; <code>Teorías/06 Arq clase6 RISC.pdf</code>, fil. 17, 26–35 y <code>Teorías/09 Arq clase9 Procesamiento paralelo.pdf</code>, fil. 40.</p>

## Diagrama

### Los 3 subsistemas de von Neumann

<!-- diagrama:inicio von-neumann -->
<figure class="dg" data-esquema="von-neumann" aria-label="Diagrama: Arquitectura de von Neumann"><div class="dg__titulo"><p class="dg__mnemo">Tres subsistemas —CPU, memoria y E/S— colgados de los mismos tres buses.</p></div><div class="dg__parte dg-bloques"><div class="dg__nodos"><div class="dg__n" data-rol="clave" data-eco="CPU" style="--i:0;--n:5;--h:205"><div class="dg__cab"><span class="dg__r">CPU</span></div><div class="dg__d"><ul><li><strong>ALU</strong></li><li><strong>UC</strong> (unidad de control)</li><li><strong>Registros</strong></li></ul></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="clave" data-eco="Memoria" style="--i:1;--n:5;--h:185"><div class="dg__cab"><span class="dg__r">Memoria</span></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="clave" data-eco="E/S" style="--i:2;--n:5;--h:265"><div class="dg__cab"><span class="dg__r">E/S</span></div><div class="dg__d"><p>El <strong>subsistema de E/S</strong> comprende los dispositivos conectados al bus del sistema que proveen los servicios de transferencia de datos con los periféricos.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="aviso" style="--i:3;--n:5;--h:32"><div class="dg__cab"><span class="dg__r">Periférico</span></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="aviso" style="--i:4;--n:5;--h:32"><div class="dg__cab"><span class="dg__r">Bus de datos · de direcciones · de control</span><span class="dg__c">los tres, compartidos por los tres subsistemas</span></div></div></div></div><p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 3.</p></figure>
<!-- diagrama:fin von-neumann -->

### Las máquinas de N direcciones

<!-- diagrama:inicio maquinas-n-direcciones -->
<figure class="dg" data-esquema="maquinas-n-direcciones" aria-label="Diagrama: Máquinas de N direcciones"><div class="dg__titulo"><p class="dg__mnemo">Cuantos menos campos tiene la instrucción, más máquinas necesita la CPU: PC, acumulador, pila.</p></div><div class="dg__parte dg-bloques"><p class="dg__pt">La misma expresión  A = (B + C) × D / E  en cada formato</p><div class="dg__nodos"><div class="dg__n" data-rol="neutro" style="--i:0;--n:5;--h:205"><div class="dg__cab"><span class="dg__r">4 direcciones</span><span class="dg__c">| COD OP | dirOP1 | dirOP2 | dirRES | dirProxInstr |</span></div><div class="dg__d"><div class="dg__cod"><span class="dg__codl">I0   ADD dirB, dirC, dirA, dirI3</span><span class="dg__codl">I1   HALT</span><span class="dg__codl">I2   DIV dirA, dirE, dirA, dirI1</span><span class="dg__codl">I3   MUL dirA, dirD, dirA, dirI2</span></div><p><strong>Cada instrucción indica dónde está la siguiente</strong>: el programa no está en orden secuencial en memoria.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:1;--n:5;--h:185"><div class="dg__cab"><span class="dg__r">3 direcciones</span><span class="dg__c">| COD OP | dirOP1 | dirOP2 | dirRES |</span></div><div class="dg__d"><div class="dg__cod"><span class="dg__codl">I0   ADD dirB, dirC, dirA</span><span class="dg__codl">I1   MUL dirA, dirD, dirA</span><span class="dg__codl">I2   DIV dirA, dirE, dirA</span><span class="dg__codl">I3   HALT</span></div><p><strong>La CPU necesita registro PC</strong> para la ejecución secuencial.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:2;--n:5;--h:265"><div class="dg__cab"><span class="dg__r">2 direcciones</span><span class="dg__c">| COD OP | dirOP1 / dirRES | dirOP2 |</span></div><div class="dg__d"><div class="dg__cod"><span class="dg__codl">I0   MOV dirA, dirB</span><span class="dg__codl">I1   ADD dirA, dirC</span><span class="dg__codl">I2   MUL dirA, dirD</span><span class="dg__codl">I4   DIV dirA, dirE</span><span class="dg__codl">I5   HALT</span></div><p><strong>CPU con registro PC y nuevas operaciones.</strong> El primer operando es también el destino.</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="neutro" style="--i:3;--n:5;--h:290"><div class="dg__cab"><span class="dg__r">1 dirección</span><span class="dg__c">| COD OP | dirOP2 |</span></div><div class="dg__d"><div class="dg__cod"><span class="dg__codl">I0   LOAD  dirB</span><span class="dg__codl">I1   ADD   dirC</span><span class="dg__codl">I2   MUL   dirD</span><span class="dg__codl">I4   DIV   dirE</span><span class="dg__codl">I5   STORE dirA</span><span class="dg__codl">I6   HALT</span></div><p><strong>CPU con registro PC y registro Acumulador, y nuevas operaciones.</strong></p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="clave" style="--i:4;--n:5;--h:320"><div class="dg__cab"><span class="dg__r">0 direcciones</span><span class="dg__c">| COD OP |</span></div><div class="dg__d"><div class="dg__cod"><span class="dg__codl">I0   PUSH dirE</span><span class="dg__codl">I1   PUSH dirD</span><span class="dg__codl">I2   PUSH dirC</span><span class="dg__codl">I3   PUSH dirB</span><span class="dg__codl">I4   ADD</span><span class="dg__codl">I5   MUL</span><span class="dg__codl">I6   DIV</span><span class="dg__codl">I7   POP  dirA</span><span class="dg__codl">I8   HALT</span></div><p><strong>CPU con registro PC, Pila y nuevas operaciones.</strong> Las operaciones no nombran operandos: <strong>los toman implícitamente de la cabecera de la pila</strong>.</p></div></div></div></div><div class="dg__nota"><p><strong>Acá aparece la pila.</strong> Como todas las operaciones hacen referencia a la misma posición —la cabecera—, <strong>la dirección del operando está implícita y no necesita incluirse en la instrucción</strong>.</p></div><p class="fuentes">Fuente: <code>Teorías/1 anexo clase 01 sobre maq_de_Ndir.pdf</code>, fil. 1–5.</p></figure>
<!-- diagrama:fin maquinas-n-direcciones -->

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 3 (von Neumann) y <code>Teorías/1 anexo clase 01 sobre maq_de_Ndir.pdf</code>, fil. 1–5 (máquinas de N direcciones; los programas van transcriptos textuales).</p>

!!! warning "No hay diagrama de cátedra de la estructura de la pila"
    La estructura de la pila —**puntero de pila, base y límite**— **no tiene
    diagrama en las teorías**: sólo aparece descrita en texto, y en **resúmenes de
    alumnos**, no en material de cátedra. **Por eso no se dibuja acá**: sería
    inventar un esquema que la cátedra nunca dio.
    <!-- TODO: falta en fuentes -->

## Ventajas y desventajas o comparaciones

### Comparación de las máquinas de N direcciones

Resolviendo la misma expresión **A = (B + C) × D / E**:

| Máquina | Formato de instrucción | Recursos que necesita la CPU | Instrucciones del programa |
|---|---|---|---|
| **4 direcciones** | `COD OP, dirOP1, dirOP2, dirRES, dirProxInstr` | Ninguno extra: **la instrucción dice dónde está la siguiente** | **4** (incluido HALT) |
| **3 direcciones** | `COD OP, dirOP1, dirOP2, dirRES` | **Registro PC** para ejecución secuencial | **4** |
| **2 direcciones** | `COD OP, dirOP1/dirRES, dirOP2` | **PC + nuevas operaciones** (aparece `MOV`) | **5** |
| **1 dirección** | `COD OP, dirOP2` | **PC + registro Acumulador + nuevas operaciones** (`LOAD`, `STORE`) | **6** |
| **0 direcciones** | `COD OP` | **PC + Pila + nuevas operaciones** (`PUSH`, `POP`) | **9** |

**La compensación (que se lee de la tabla):** a **menos direcciones por
instrucción**, **instrucciones más cortas** pero **programas más largos** y **más
recursos internos en la CPU**.

!!! warning "Esta lectura comparativa es inferida de las filminas"
    El anexo **muestra los 5 programas y anota qué recursos necesita cada CPU**,
    pero **no incluye un texto que saque explícitamente la conclusión de la
    compensación tamaño-de-instrucción vs. cantidad-de-instrucciones**. La tabla
    de arriba **cuenta lo que las propias filminas muestran**; la interpretación
    de la última línea conviene contrastarla con Stallings (capítulo 10) antes de
    escribirla como afirmación de cátedra.

### Los 3 métodos de pasaje de parámetros

| | **Vía registros** | **Vía memoria** | **Vía pila** |
|---|---|---|---|
| **Ventaja** | **Método sencillo** | **Más capacidad** para el pasaje y utilización | **El más usado.** **Independiente de memoria y registros**; **los registros no tienen que modificarse** en las subrutinas |
| **Desventaja** | **Limitado por el número de registros** disponibles; hay que **documentar** qué registros se usan | **Difícil de estandarizar** | **Hay que comprender bien cómo funciona**, porque la pila **es usada por el usuario y por el sistema** |

### Parámetros por valor vs. por referencia

Ver la tabla en [Pasaje de parámetros](#pasaje-de-parametros): por **valor** se
copia el dato y **el procedimiento no puede modificar el original**; por
**referencia** se pasa la dirección y **sí puede modificarlo**.

<p class="fuentes">Fuente: <code>Teorías/1 anexo clase 01 sobre maq_de_Ndir.pdf</code>, fil. 1–5 y <code>Finales/Resumen AC Guaymas.docx.pdf</code>, p. 1–2 (<strong>resumen de alumno</strong>).</p>

## Ejemplo del curso

### A = (B + C) × D / E en las 5 máquinas

**Es el único ejemplo del curso para este tema**, y está desarrollado completo en
[Máquinas de N direcciones](#maquinas-de-n-direcciones): la misma expresión
resuelta en máquinas de 4, 3, 2, 1 y 0 direcciones.

### El uso de la pila en la interrupción del MSX88

El ejemplo de cátedra donde la pila aparece funcionando: **el ciclo apilar → salto
al servicio → RTI → desapilar** de la clase 2, con `IRET` extrayendo **6 bytes** de
la pila del MSX88 (4 de dirección de retorno + 2 de registro de estado).
[Ver interrupciones](interrupciones.md#ejemplo-del-curso).

### La Práctica 4 — pila, subrutina y convención en WinMIPS64

La **Práctica 4 resuelta** es el ejemplo del curso para subrutinas y pila. Sus
objetivos declarados: *familiarizarse con los conceptos que rodean a la escritura
de subrutinas en una arquitectura RISC; **uso normalizado de los registros, pasaje
de parámetros y retorno de resultados, generación y manejo de la pila y anidamiento
de subrutinas***.

**El final no toma assembly**, así que acá va sólo lo conceptual.

#### Convención de registros del MIPS

| Registro | Rol en la convención | ¿Se preserva? |
|---|---|---|
| **`$a0`, `$a1`** | **Parámetros de entrada** a la subrutina | **No** |
| **`$v0`** | **Retorno del valor** al programa principal (parámetro de salida) | **No** |
| **`$ra`** | **Dirección de retorno** | — |
| **`$t0`…`$t9`** | **Temporales** | **No preservados** |
| **`$s0`…`$s7`** | Variables de subrutina | **Sí: hay que preservar sus valores** |
| **`$sp`** (`r29`) | **Puntero de pila** | — |

#### Cómo funcionan `jal` y `jr`

- **`jal` (*jump and link*)** salta a la etiqueta —dirección de la primera
  instrucción de la subrutina— y **además salva en `$ra` la dirección de retorno**,
  que es **la dirección del `jal` + 4**, es decir, la instrucción siguiente.
- **`jr $ra`** **carga en el PC la dirección salvada en `$ra`**. Es **equivalente
  al `ret`**.

#### Subrutinas anidadas: por qué hay que salvar `$ra`

Si la subrutina necesita **invocar a otra subrutina**:

> **Debe guardar el valor que contiene `$ra` previo a invocar a la otra subrutina,
> para no perderlo con ese próximo salto. Una vez que se retorna de la segunda
> subrutina se debe actualizar nuevamente el valor en `$ra` para que pueda retornar
> al programa principal.**

**Éste es exactamente el motivo por el que se necesita una pila:** con un solo
registro de retorno, el anidamiento obliga a apilar.

#### Los errores típicos de convención que corrige la práctica

| Error | Por qué está mal | Cómo se arregla |
|---|---|---|
| Usar `$t0`/`$t1` como parámetros de entrada y `$t2` como retorno | **No respeta la convención** | Usar **`$a0` y `$a1`** de entrada y devolver en **`$v0`** |
| Usar **`$a0` después del llamado a subrutina** | **`$a0` es un registro no preservado**: la subrutina llamada podría modificarlo —por ejemplo si a su vez llama a otra subrutina y le pasa un parámetro por `$a0`— | **Copiarlo a un `$s`** (por ejemplo `$s0`) antes del `jal` |
| Usar `$t0`, `$t1`, `$t2` **después** de cada llamada dentro de un lazo | **Son temporales**: pueden ser modificados dentro de la subrutina | Usar **`$s0`, `$s1`, `$s2`** |
| Una subrutina modifica `$s0` | **El programa principal esperaría que se conserve** | Salvarlo y restaurarlo |

!!! tip "La regla que se lee de todo el ejercicio"
    Los **temporales `$t` se pueden usar libremente si sólo se leen antes del
    `jal` o después de volver**; **si su valor tiene que sobrevivir a una llamada,
    hay que usar `$s`** —y entonces es la subrutina la que debe preservarlos—.

#### PUSH y POP implementados a mano

**En WinMIPS no existen las instrucciones PUSH y POP**, así que deben implementarse
con otras. Y **el registro SP es en realidad un registro usual, `r29`**, que por
convención se llama **`$sp`**. Como **los registros ocupan 8 bytes**, el push y el
pop **deben modificar `$sp` con ese valor**:

| Operación | Qué hace |
|---|---|
| **PUSH** | **Decrementar `$sp` en 8** y luego **guardar el registro en `0($sp)`** |
| **POP** | **Leer el registro desde `0($sp)`** y luego **incrementar `$sp` en 8** |

Esto confirma en concreto lo que dice la teoría de la pila: **crece hacia
direcciones más bajas** y **`$sp` apunta al tope**.

#### Los 3 modos de pasaje que ejercita la práctica

- **Por registros y por valor:** la versión base de la subrutina `potencia`, con
  la base en `$a0`, el exponente en `$a1` y el resultado en `$v0`.
- **Por referencia:** se pasa **la dirección** y la subrutina hace un `ld` para
  obtener el contenido —*"contenido de la dirección de memoria exponente"*—.
  También el ejercicio de `vector_cuadrado`, que **recibe la dirección de un
  vector, por referencia**.
- **Por pila:** la variante del ejercicio 7, donde los parámetros se apilan antes
  del `jal` y la subrutina los recupera desde `0($sp)`.

<p class="fuentes">Fuente: <code>Prácticas/Practica 4 - Resolución - AC2025.pdf</code>, p. 5–13.</p>

## Repaso de este tema

Terminaste de leer. Ahora **producí**, que es lo que se evalúa:

<ul class="pract-repaso">
  <li><a href="../../practica/conceptos/?tema=von-neumann-y-pila">Armá la respuesta de Von Neumann y pila</a></li>
  <li><a href="../../practica/conceptos/?tema=von-neumann-y-pila">Ordená sus secuencias</a></li>
  <li><a href="../../practica/quiz/?tema=von-neumann-y-pila">Quiz conceptual</a></li>
  <li><a href="../../practica/juego/?tema=von-neumann-y-pila">Contrarreloj sólo de este tema</a></li>
  <li><a href="../../practica/fichas/?tema=von-neumann-y-pila">Fichas de recuperación activa</a></li>
</ul>

## Preguntas de final sobre este tema

[:material-help-box: Ver el banco de preguntas de von Neumann y pila](../finales/temas/von-neumann-y-pila.md)

## Fuentes citadas

**De cátedra:**

- `Teorías/Arq Clase1 Repaso OC.pdf` — 131 filminas. **Es la fuente principal del
  tema.** fil. 32–40 decisiones de diseño del repertorio · fil. 41–48 técnicas de
  almacenamiento · fil. 49–56 tipos de instrucciones · fil. 58–62 modos de
  direccionamiento · fil. 63–67 ciclo de instrucción · fil. 77–86 pila ·
  fil. 87–96 subrutinas · fil. 97–121 pasaje de parámetros · fil. 122–127
  anidamiento.
- `Teorías/1 anexo clase 01 sobre maq_de_Ndir.pdf` — 5 filminas. Máquinas de N
  direcciones.
- `Teorías/03 Arq clase3 EntradaSalida.pdf` — fil. 3, el modelo de von Neumann de 3
  subsistemas.
- `Teorías/02 Arq clase2 Interrupciones.pdf` — fil. 5–7, 26, la pila en el
  tratamiento de interrupciones.
- `Teorías/2 anexo clase 02 ejer_int_en _MSX88.pdf` — fil. 14, `IRET` y los 6 bytes.
- `Teorías/6 anexo clase 06 sobre_winmips.pdf` — fil. 22, 26, MIPS sin pila de
  hardware.
- `Teorías/06 Arq clase6 RISC.pdf` — fil. 17, 26–35, ventana de registros.
- `Teorías/09 Arq clase9 Procesamiento paralelo.pdf` — fil. 40, la pila de cada
  hebra.

**Stallings** (tercer escalón: es el texto base declarado por la cátedra, pero no
es lo que se dio en clase; va señalado con un aviso donde se usa):

- `Libro/Stallings - Organizacion y Arquitectura de Computadores - 7ma ed.pdf` —
  p. 408–415, capítulo 11, *«Modos de direccionamiento y formatos»*: el desarrollo
  de cada modo, la Figura 11.1 y la Tabla 11.1 de ventajas y desventajas.

**Prácticas resueltas** (segundo escalón de la jerarquía, para los "ejemplos del
curso"):

- `Prácticas/Practica 4 - Resolución - AC2025.pdf` — p. 5–13. *"Introducción al
  WinMIPS64. Pila, Subrutina y Convención"*: convención de registros, `jal`/`jr`,
  anidamiento, PUSH/POP implementados a mano, pasaje por registros / referencia /
  pila.

**Resúmenes de alumnos** —usados sólo donde la teoría no cubre el punto, y
señalados como tales en cada sección—:

- `Resumen Arquitectura (2).pdf` — p. 1. Pila, subrutinas y pasaje de argumentos.
  Es el que más se apega a Stallings.
- `Finales/Resumen AC Guaymas.docx.pdf` — p. 1–2, "Clase 1 – Repaso": pila, pasaje
  de parámetros, subrutinas, anidamiento.
- `Finales/Resumen Arq oct2022.docx.pdf` — p. 20, funciones principales de la pila.

<!-- stallings:inicio von-neumann-y-pila -->
<details class="st__det"><summary><strong>Dónde leer esto en Stallings</strong> <span>(4 capítulos)</span></summary><section class="st" data-tema="von-neumann-y-pila"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 3</span><span class="st__ct">Perspectiva de alto nivel del funcionamiento y de las interconexiones</span><span class="st__cp">pp. 57–102</span></p><ul class="st__secs"><li><span class="st__num">3.1</span><span class="st__t">Componentes del computador</span><span class="st__p">p.&nbsp;58</span></li><li><span class="st__num">3.2</span><span class="st__t">Funcionamiento del computador</span><span class="st__p">p.&nbsp;61</span></li></ul><p class="st__nota">El modelo de von Neumann y el ciclo de instrucción básico.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 10</span><span class="st__ct">Repertorios de instrucciones: características y funciones</span><span class="st__cp">pp. 347–406</span></p><ul class="st__secs"><li><span class="st__num">10.1</span><span class="st__t">Características de las instrucciones máquina</span><span class="st__p">p.&nbsp;350</span></li><li><span class="st__num">10.4</span><span class="st__t">Tipos de operaciones</span><span class="st__p">p.&nbsp;361</span></li></ul><p class="st__nota">Los <strong>elementos de una instrucción</strong> y el número de direcciones son 10.1. <strong>Llamada a procedimiento, retorno y el uso de la pila para el pasaje de parámetros</strong> están dentro de 10.4, al final.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 11</span><span class="st__ct">Repertorio de instrucciones: modos de direccionamiento y formatos</span><span class="st__cp">pp. 407–436</span></p><ul class="st__secs"><li><span class="st__num">11.1</span><span class="st__t">Direccionamiento</span><span class="st__p">p.&nbsp;409</span></li><li><span class="st__num">11.3</span><span class="st__t">Formatos de instrucciones</span><span class="st__p">p.&nbsp;420</span></li></ul><p class="st__nota"><strong>Los modos de direccionamiento que las fil. 59–62 dan sólo como esquemas</strong> están desarrollados uno por uno en 11.1, pp. 408–415, con la figura 11.1 y la tabla 11.1. Es de donde salió esa parte de la ficha.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 12</span><span class="st__ct">Estructura y funcionamiento del procesador</span><span class="st__cp">pp. 437–484</span></p><ul class="st__secs"><li><span class="st__num">12.2</span><span class="st__t">Organización de los registros</span><span class="st__p">p.&nbsp;440</span></li><li><span class="st__num">12.3</span><span class="st__t">Ciclo de instrucción</span><span class="st__p">p.&nbsp;446</span></li></ul><p class="st__nota">El ciclo de instrucción detallado, con el ciclo indirecto.</p></div></section></details>
<!-- stallings:fin von-neumann-y-pila -->
