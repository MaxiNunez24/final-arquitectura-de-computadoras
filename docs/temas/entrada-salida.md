# Entrada/Salida

<!-- audio:inicio entrada-salida -->
<div class="audio" data-slug="entrada-salida"><p class="audio__cab"><strong>Escuchar esta ficha</strong><span class="audio__dur">20:16</span></p><audio class="audio__el" controls preload="none" src="/final-arquitectura-de-computadoras/audio/entrada-salida.mp3"></audio><script type="application/json" class="audio__datos">{"slug": "entrada-salida", "capitulos": [{"t": 0.0, "titulo": "Entrada/Salida"}, {"t": 2.09, "titulo": "Definición"}, {"t": 52.84, "titulo": "Desarrollo"}, {"t": 591.55, "titulo": "Diagrama"}, {"t": 775.2, "titulo": "Ventajas y desventajas o comparaciones"}, {"t": 839.92, "titulo": "Ejemplo del curso"}, {"t": 1174.45, "titulo": "Repaso de este tema"}, {"t": 1179.91, "titulo": "Preguntas de final sobre este tema"}, {"t": 1186.44, "titulo": "Fuentes citadas"}], "anexo": [{"id": "ac-tabla-1", "tipo": "tabla", "cols": ["Categoría", "Ejemplos"]}, {"id": "ac-tabla-2", "tipo": "tabla", "cols": ["Paralelo", "Serie"]}, {"id": "ac-tabla-3", "tipo": "tabla", "cols": ["#", "Estrategia", "Descripción"]}, {"id": "ac-tabla-4", "tipo": "tabla", "cols": ["Nivel", "Composición", "Participación de la CPU"]}, {"id": "ac-tabla-5", "tipo": "tabla", "cols": ["Con espera de respuesta", "Administrada por interrupción"]}, {"id": "ac-tabla-6", "tipo": "tabla", "cols": ["Memory-mapped", "Espacio separado (Intel)"]}, {"id": "ac-formula-1", "tipo": "formula", "texto": "Tiempo = 10.000 × 10 instr × 10⁻⁸ s = 10⁻³ s"}, {"id": "ac-formula-2", "tipo": "formula", "texto": "Tiempo = 10⁷ × 10 instr × 10⁻⁸ s = 1 s."}, {"id": "ac-tabla-7", "tipo": "tabla", "cols": ["Registro", "Dirección", "Rol"]}, {"id": "ac-tabla-8", "tipo": "tabla", "cols": ["Señal", "Sentido", "Función"]}]}</script><details class="audio__anexo"><summary><strong>Anexo</strong> <span>lo que el audio no puede leer (10 cosas)</span></summary><ol class="audio__lista"><li><a class="audio__nx" href="#ac-tabla-1">Tabla 1</a><span class="audio__que">Categoría · Ejemplos</span><span class="audio__donde">Definición</span></li><li><a class="audio__nx" href="#ac-tabla-2">Tabla 2</a><span class="audio__que">Paralelo · Serie</span><span class="audio__donde">Tipos de puerto de E/S</span></li><li><a class="audio__nx" href="#ac-tabla-3">Tabla 3</a><span class="audio__que"># · Estrategia · Descripción</span><span class="audio__donde">Identificación de la fuente de interrupción en E/S</span></li><li><a class="audio__nx" href="#ac-tabla-4">Tabla 4</a><span class="audio__que">Nivel · Composición · Participación de la CPU</span><span class="audio__donde">Niveles de transferencia de E/S</span></li><li><a class="audio__nx" href="#ac-tabla-5">Tabla 5</a><span class="audio__que">Con espera de respuesta · Administrada por interrupción</span><span class="audio__donde">E/S programada con espera vs. administrada por interrupción</span></li><li><a class="audio__nx" href="#ac-tabla-6">Tabla 6</a><span class="audio__que">Memory-mapped · Espacio separado (Intel)</span><span class="audio__donde">E/S memory-mapped vs. espacio separado</span></li><li><a class="audio__nx" href="#ac-formula-1">Fórmula 1</a><span class="audio__que"><code>Tiempo = 10.000 × 10 instr × 10⁻⁸ s = 10⁻³ s</code></span><span class="audio__donde">Caso 1 — Transferencia a una impresora (periférico lento)</span></li><li><a class="audio__nx" href="#ac-formula-2">Fórmula 2</a><span class="audio__que"><code>Tiempo = 10⁷ × 10 instr × 10⁻⁸ s = 1 s.</code></span><span class="audio__donde">Caso 2 — Transferencia a un disco (periférico rápido)</span></li><li><a class="audio__nx" href="#ac-tabla-7">Tabla 7</a><span class="audio__que">Registro · Dirección · Rol</span><span class="audio__donde">Registros del PIO</span></li><li><a class="audio__nx" href="#ac-tabla-8">Tabla 8</a><span class="audio__que">Señal · Sentido · Función</span><span class="audio__donde">El protocolo Centronics</span></li></ol></details></div>
<!-- audio:fin entrada-salida -->

## Definición

En la primera clase del curso se presentó el modelo de **arquitectura de von
Neumann** basado en 3 subsistemas: **CPU, Memoria y E/S**, vinculados por el bus
de datos, el bus de direcciones y el bus de control.

**El subsistema de E/S comprende los dispositivos que están conectados al bus del
sistema y proveen los servicios de transferencia de datos con los periféricos.**

Debido a la gran variedad de periféricos con los que se requiere intercambiar
información, el subsistema de E/S tiene que ser lo suficientemente **flexible**
para permitir:

- Transmisión de **diferentes cantidades de datos**.
- Rango de **velocidades de transmisión** muy amplio.
- **Diferentes formatos de dato** y tamaño de palabra.

En general, **todos los periféricos son más lentos que la CPU y la memoria**. Los
dispositivos que forman parte del subsistema de E/S permiten **descongestionar el
trabajo de la CPU**.

**Tipos de periféricos más comunes:**

| Categoría | Ejemplos |
|---|---|
| Comunicación hombre-máquina | monitor/pantalla, mouse, teclado |
| Almacenamiento | disco duro, CD, DVD |
| Impresión | impresora, escáner |
| Comunicación con dispositivos remotos | módem, placa de red |
| Multimedia | micrófono, parlantes |
| Automatización y control | sensores, alarmas, adquisición de datos |

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 3–5.</p>

## Desarrollo

### El módulo de E/S

Los **módulos de interfaz de E/S** son los dispositivos más sencillos para
implementar las transferencias de E/S con periféricos. Los **puertos de E/S**
conectan la interfaz entre el procesador/memoria y un periférico. Por lo común
son administrados por el **SO a través de drivers específicos**.

La conexión con el periférico provee **2 tipos de información**:

1. **Datos:** información útil a transferir.
2. **Control y estado:** información que permite realizar la transferencia, en lo
   posible libre de errores. Por ejemplo: sentido de la transferencia (entrada,
   salida), operación (lectura, escritura), estado del periférico (listo, no
   listo, en falla).

**El módulo de E/S debe ejecutar 2 tipos de comunicaciones:**

=== "Hacia el periférico (externas)"

    - Transferir datos con el periférico, incluida la **adaptación eléctrica**.
    - **Controlar y temporizar** uno o más dispositivos externos.
    - **Almacenar temporalmente** datos (*buffer*).
    - **Detectar errores**.

=== "Hacia el bus (internas, con CPU y memoria)"

    - **Interpretar las órdenes** que recibe de la CPU y transmitirlas al
      periférico.
    - **Transferir datos** con la CPU (registros) y la memoria.
    - **Informar a la CPU** del estado del periférico.

### Estructura interna del módulo de E/S

El esquema detallado tiene dos caras: la **interfaz al bus del sistema** y la
**interfaz a dispositivos externos**, unidas por la **lógica de E/S**.

Hacia el sistema, los recursos **"visibles" a la CPU** (y al programador) son
básicamente **registros**. Existen 2 tipos:

- **Registros de datos:** contienen la información útil recibida desde, o
  transmitida a, el periférico.
- **Registros de control y estado:** controlan las características de la
  transferencia y almacenan señales de estado de la comunicación (falla, no
  listo, etc.).

Del bus del sistema entran el **bus de datos**, las **líneas de dirección** y las
**líneas de control**; del otro lado salen las líneas de **datos, estado y
control** hacia el dispositivo externo, manejadas por la **lógica del interfaz a
dispositivo externo**.

<!-- practica:inicio INL-ES-01 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-ES-01"></div>
<script type="application/json" id="in-INL-ES-01">{"items":[{"id":"INL-ES-01","tema":"entrada-salida","tema_nombre":"Entrada/Salida","consigna":"¿Qué ve la CPU del módulo de E/S?","opciones":[{"texto":"Las líneas hacia el dispositivo externo.","explicacion":"Ésa es la otra cara del módulo, la que da al periférico."},{"texto":"La lógica de E/S que une ambas interfaces.","explicacion":"Es interna al módulo: la CPU no la accede."},{"texto":"Registros: de datos, y de control y estado.","explicacion":"Correcto. Son los recursos «visibles» a la CPU y al programador."},{"texto":"El buffer y el transductor del periférico.","explicacion":"Son bloques funcionales del periférico, del otro lado del módulo."}],"correctas":[2],"fuente":"Teorías/03 Arq clase3 EntradaSalida.pdf, fil. 14–16."}],"temas":[]}</script>
<!-- practica:fin INL-ES-01 -->

### El periférico del otro lado

Un periférico tiene **2 bloques funcionales** que manejan la comunicación con el
módulo de E/S:

1. **Hacia el exterior del periférico:**
    - **Sección de manipulación de datos** (buffer / transductor): almacena y
      convierte los datos a intercambiar con el periférico.
    - **Sección de control y estado** (lógica de control): recibe y genera las
      señales de control y estado del periférico.
2. **Hacia el módulo de E/S:**
    - Sección de manipulación de datos.
    - Sección de manipulación de señales de control y de estado.

### Tipos de puerto de E/S

Existen **2 tipos básicos: serie y paralelo.**

| | **Paralelo** | **Serie** |
|---|---|---|
| **Líneas de dato** | Varias (n): transfiere **n bits simultáneamente** entre el puerto y el periférico | **1 línea** de dato |
| **Ejemplos** | Impresora paralelo, scanner | Impresora serie, red Ethernet, mouse, teclado |
| **Cableado** | Requiere un cable que incluya **al menos los n bits** de datos → método **bastante costoso** | Cable sencillo. El **costo es mucho menor** |
| **Velocidad** | Transmite de a n bits simultáneamente | Los datos deben **serializarse** —1 bit por vez, uno a continuación del otro—, lo que **en teoría** sería mucho más lento |

### Dispositivos de E/S más complejos

Las puertas de E/S son un tipo particular de dispositivo de E/S. Hay otros
dispositivos más complejos que, además de la tarea básica de implementar la
transferencia de datos, proveen otras prestaciones:

- **Ocultar las propiedades particulares del dispositivo periférico a la CPU:**
  temporizados, formatos, electromecanismos, etc.
- **Manejar múltiples dispositivos simultáneamente.**
- **Controlar varias funciones** del dispositivo.

### Registros de un puerto de E/S

Desde el punto de vista de la CPU, una operación de E/S requiere **acceder a los
registros internos del módulo de interfaz de E/S**. Los registros pueden ser de
lectura y/o escritura, y hay 2 tipos:

- **De DATOS:** intervienen en la transferencia de entrada o de salida del dato a
  intercambiar entre el sistema de cómputo y el periférico.
    - **Operación de entrada:** lectura de un registro de dato de entrada —un
      registro **escrito por el periférico y leído por la CPU**—.
    - **Operación de salida:** escritura de un registro de dato de salida —un
      registro **escrito por la CPU y leído por el periférico**—.
- **De CONTROL y ESTADO:** controlan y registran el funcionamiento del módulo, la
  transferencia y el periférico.
    - **Control:** adecuar la configuración del módulo para ajustar formatos,
      sincronizaciones, etc.
    - **Estado:** registrar el estado operativo del módulo y del periférico.

### Acceso al subsistema de E/S

Desde el punto de vista de la CPU, el subsistema de E/S está compuesto por un
**conjunto de registros** a los que accede para una operación de entrada o de
salida. Existen **2 técnicas de acceso** a estos registros:

=== "E/S compartida con memoria (*memory-mapped*)"

    - Los registros de los dispositivos de E/S y la memoria **comparten un único
      espacio de direcciones**.
    - Los registros de E/S **se comportan idéntico a una memoria de
      lectura/escritura**.
    - **No hay instrucciones específicas de E/S:** se usan las mismas
      instrucciones de movimiento de datos a memoria.
        - Ej.: `MOV Reg_dato, AL`, donde `Reg_dato` es la dirección de un
          registro de salida del módulo de E/S —dirección idéntica a la
          correspondiente a una posición de memoria—.

=== "E/S separada de memoria (modelo Intel)"

    - Los registros de E/S y la memoria están en **diferentes espacios de
      direcciones**.
    - Dado que el **bus de direcciones es compartido** por la memoria y el
      subsistema de E/S, se requieren **señales de control adicionales** para
      identificar a dónde está accediendo la CPU: a la memoria o a la E/S.
    - **Hay instrucciones específicas de E/S**, distintas de las de acceso a
      memoria. Cuando se ejecutan, en el bus de control se identifica el acceso
      al mapa de direcciones de E/S; para el resto de las instrucciones se
      identifica el acceso a la memoria.
        - **Entrada:** `IN dest, fuente` — `dest` es AL o AX (8 o 16 bits) y
          `fuente` un número de 8 bits sin signo (0 a 255) o DX (0 a 65535).
        - **Salida:** `OUT dest, fuente` — `fuente` es AL o AX (8 o 16 bits) y
          `dest` un número de 8 bits sin signo (0 a 255) o DX (0 a 65535).

<!-- practica:inicio INL-ES-02 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-ES-02"></div>
<script type="application/json" id="in-INL-ES-02">{"items":[{"id":"INL-ES-02","tema":"entrada-salida","tema_nombre":"Entrada/Salida","consigna":"En E/S separada de memoria, ¿por qué hacen falta señales de control extra?","opciones":[{"texto":"Porque IN y OUT no alcanzan para direccionar toda la memoria.","explicacion":"El alcance de IN/OUT no es el motivo."},{"texto":"Porque el bus de direcciones es compartido y hay que decir si se accede a memoria o a E/S.","explicacion":"Correcto. Los espacios de direcciones son distintos, pero el bus es el mismo."},{"texto":"Porque los registros de E/S se comportan como memoria de lectura/escritura.","explicacion":"Eso es lo que pasa en memory-mapped, que es la técnica opuesta."},{"texto":"Porque hay que avisar cuándo termina la transferencia.","explicacion":"Ese aviso es el pedido de interrupción, que pertenece a la gestión de la transferencia."}],"correctas":[1],"fuente":"Teorías/03 Arq clase3 EntradaSalida.pdf, fil. 20–23."}],"temas":[]}</script>
<!-- practica:fin INL-ES-02 -->

### Gestión de la transferencia: las 3 técnicas

Desde el punto de vista de la gestión para transferir datos entre el sistema de
cómputo y el periférico, existen **3 estrategias básicas de implementación**:

1. **E/S programada y espera de respuesta**
2. **E/S programada y administrada por interrupción**
3. **E/S con acceso directo a memoria (DMA)**

**Las 2 primeras opciones requieren intervención directa de la CPU**, es decir
que la CPU participa en la transferencia de **todos** los datos (byte o word) a
transferir.

#### 1. E/S programada y espera de respuesta

La CPU interviene directamente en la transferencia de cada unidad de información
(byte, word) con el módulo. Tiene **control casi directo** sobre la operación de
E/S: comprueba el estado del dispositivo, envía los comandos requeridos —por
ejemplo de lectura o escritura— y realiza la transferencia de todos los datos, de
a uno.

En cada dato que es transferido, la CPU **espera** que el módulo de E/S termine
la operación —típicamente que el periférico "acepte" el dato—. **Durante la
espera la CPU permanece ociosa (no deseable).**

**Secuencia de acciones que ejecuta la CPU:**

1. La CPU verifica el estado del periférico (preparado / no preparado) leyendo un
   registro del módulo de interfaz.
2. Examina el estado del periférico chequeando el bit (o bits) que identifican
   dicho estado.
3. Si el dispositivo **no está listo** (por ejemplo bit = 0), la CPU **vuelve al
   paso 1**. Este lazo significa que la CPU **"espera"** hasta que el periférico
   se pone en "preparado", es decir, listo para la transferencia.
4. Cuando el dispositivo está listo, la CPU transfiere **1 dato** hacia o desde
   el módulo de interfaz.
5. Si hay más datos que transferir, vuelve al paso 1.
6. Si se completó la transferencia, termina el servicio de E/S.

#### 2. E/S programada y administrada por interrupción

La CPU **sigue interviniendo directamente** en la transferencia de cada unidad de
información con el módulo. La diferencia: **cada vez que el módulo está listo —o
completó una transferencia— avisa a la CPU con un pedido de interrupción.**

- La CPU **no tiene que ejecutar el lazo de comprobación del estado del módulo**
  (pasos 1, 2 y 3 de la técnica anterior). Sólo inicia la transferencia al
  recibir el pedido de interrupción del periférico.
- Durante el tiempo que el periférico no está listo, **la CPU no tiene que
  esperar: puede seguir ejecutando otra tarea.**

**Secuencia para una transferencia de entrada de 1 dato** (por ejemplo, 1
carácter):

1. La CPU inicia la operación de lectura (entrada) enviando una orden de lectura
   (`READ`) al módulo de E/S.
2. El módulo de E/S solicita el dato al periférico.
3. El periférico busca el dato, **mientras la CPU continúa con sus tareas**.
4. Cuando el módulo de E/S tiene el dato enviado por el periférico, emite un
   **pedido de interrupción** a la CPU.
5. La CPU detecta el pedido, interrumpe el proceso y bifurca al servicio de la
   interrupción.
6. Durante la interrupción, la CPU **lee el dato** desde el módulo de E/S.
7. La CPU retorna a la tarea interrumpida.

#### 3. E/S con acceso directo a memoria (DMA)

Es la tercera técnica, en la que la CPU **no interviene** en la transferencia de
cada dato.

[:material-arrow-right-circle: Ver la ficha completa de DMA](dma.md)

<!-- practica:inicio INL-ES-03 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-ES-03"></div>
<script type="application/json" id="in-INL-ES-03">{"items":[{"id":"INL-ES-03","tema":"entrada-salida","tema_nombre":"Entrada/Salida","consigna":"¿Qué cambia al pasar de E/S con espera a E/S por interrupción?","opciones":[{"texto":"Desaparece el lazo de comprobación del estado del módulo.","explicacion":"Correcto: se saltean los pasos 1, 2 y 3 de la técnica con espera."},{"texto":"La CPU deja de intervenir en la transferencia de cada dato.","explicacion":"No. Sigue interviniendo en cada dato; la que deja de intervenir es el DMA."},{"texto":"Mientras el periférico no está listo, la CPU puede hacer otra tarea.","explicacion":"Correcto. Es exactamente la ganancia de la técnica."},{"texto":"Se elimina el problema de identificar qué dispositivo pidió atención.","explicacion":"Al contrario: aparece, y por eso se desarrollan polling, daisy chain y vectorizado."}],"correctas":[0,2],"fuente":"Teorías/03 Arq clase3 EntradaSalida.pdf, fil. 24–32."}],"temas":[]}</script>
<!-- practica:fin INL-ES-03 -->

### Identificación de la fuente de interrupción en E/S

Cuando hay varios dispositivos periféricos, con esta forma de administración de
las transferencias se requiere poder **identificar la fuente de la
interrupción**. Existen varias estrategias distintas:

| # | Estrategia | Descripción |
|---|---|---|
| **1** | **Diferentes líneas de interrupción** | Una línea de interrupción por cada dispositivo. **Es sencilla de implementar.** Hay una **limitación en la cantidad de dispositivos** a conectar, debido a la cantidad restringida de señales de interrupción que puede manejar la CPU. |
| **2** | **Una sola línea + encuesta por software** | Se dispone de 1 sola línea para todos los dispositivos. Cuando ocurre el pedido, la CPU tiene que **consultar a cada dispositivo** —a cada módulo de E/S— para determinar quién fue el demandante. Este esquema de encuesta, también conocido como *polling*, **puede resultar sumamente lento**. |
| **3** | **Una sola línea + conexión en cadena (*daisy chain*)**, tipo *hard poll* (encuesta por hardware) | Se dispone de 1 sola línea INTR para todos. La línea de respuesta de la CPU **INTA** (reconocimiento de interrupción) se conecta **encadenadamente** a todos los módulos —conexión tipo "margarita"—. Una vez enviada la confirmación de parte de la CPU, el módulo que está **más adelante** en la conexión (más próximo a la CPU) responde colocando en el bus un **vector (palabra)** que lo identifica. Si hay otros pedidos más abajo del que respondió, **deberán esperar** la terminación del servicio del que respondió. |
| **4** | **Una sola línea + vectorizado** | Se dispone de 1 sola línea INTR para todos. Un **controlador dedicado (PIC)** provee el vector que identifica la fuente de interrupción. Las líneas de interrupción tienen un **orden de prioridad**: las de más prioridad pueden interrumpir a las de menor prioridad. **Si existe un maestro del bus, sólo él puede interrumpir.** |

!!! note "Relación con lo visto en la clase de interrupciones"
    La clase 2 presenta **3 opciones** para identificar el origen del pedido
    (una línea por interrupción, polling por software, vectorizado por
    hardware). La clase 3, al aplicarlo a E/S, desdobla la identificación por
    hardware en **daisy chain** y **vectorizado con PIC**, quedando 4
    estrategias. No es una contradicción: es el mismo esquema con más detalle.
    [Ver interrupciones](interrupciones.md).

### Niveles de transferencia de E/S

Las transferencias de E/S se pueden dividir, **en función de la capacidad para
interactuar con los periféricos**, en varios niveles:

| Nivel | Composición | Participación de la CPU |
|---|---|---|
| **1** | CPU + módulo de interfaz de E/S o controlador | La CPU **controla directamente** los periféricos e interfaz, y administra la transferencia **por programa (con espera)** |
| **2** | CPU + módulo de interfaz de E/S o controlador **con interrupción** | La CPU controla directamente los periféricos y administra la transferencia **con programa e interrupciones** |
| **3** | **DMA** (DMAC + módulo de E/S) | La CPU **no interviene directamente**: sólo prepara y supervisa la transferencia |
| **4** | **Canal de E/S básico** (procesador básico + módulo de E/S) | La CPU **interviene mínimamente** |
| **5** | **Canal de E/S inteligente** (procesador inteligente + módulo de E/S) | La CPU **no interviene**, excepto en situaciones especiales |

Los niveles 4 y 5 —los **canales de E/S**— representan una extensión al concepto
de DMA: [ver la ficha de DMA](dma.md).

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 6–13, 14–16, 17–19, 20–23, 24–32, 59.</p>

## Diagrama

### Estructura interna del módulo de E/S

<!-- diagrama:inicio modulo-es -->
<figure class="dg" data-esquema="modulo-es" aria-label="Diagrama: Estructura interna del módulo de E/S"><div class="dg__titulo"><p class="dg__mnemo">Del bus para abajo: registros de datos y de estado/control, lógica de E/S, y la interfaz al dispositivo.</p></div><div class="dg__parte dg-bloques"><div class="dg__nodos"><div class="dg__n" data-rol="aviso" style="--i:0;--n:4;--h:32"><div class="dg__cab"><span class="dg__r">Interfaz al bus del sistema</span><span class="dg__c">datos · dirección · control</span></div><div class="dg__d"><ul><li>Bus de datos</li><li>Líneas de dirección</li><li>Líneas de control</li></ul></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__grupo" style="--h:185"><p class="dg__grupo-h">Módulo de E/S</p><span class="dg__via">bus de datos</span><div class="dg__n" data-rol="clave" style="--i:0;--n:4;--h:205"><div class="dg__cab"><span class="dg__r">Registros de datos</span></div><div class="dg__d"><p>Información útil recibida desde, o transmitida a, el periférico.</p></div></div><div class="dg__n" data-rol="clave" style="--i:1;--n:4;--h:185"><div class="dg__cab"><span class="dg__r">Registros de estado y control</span></div><div class="dg__d"><p>Controlan las características de la transferencia y almacenan señales de estado de la comunicación (falla, no listo, etc.). Son los <strong>recursos visibles a la CPU</strong> y al programador: básicamente <strong>registros</strong>.</p></div></div><span class="dg__via">líneas de dirección y de control</span><div class="dg__n" data-rol="neutro" style="--i:2;--n:4;--h:265"><div class="dg__cab"><span class="dg__r">Lógica de E/S</span></div></div><div class="dg__n" data-rol="neutro" style="--i:3;--n:4;--h:290"><div class="dg__cab"><span class="dg__r">Lógica del interfaz a dispositivo externo</span><span class="dg__c">datos · estado · control</span></div></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__grupo" style="--h:265"><p class="dg__grupo-h">Periférico</p><div class="dg__n" data-rol="neutro" style="--i:0;--n:2;--h:205"><div class="dg__cab"><span class="dg__r">Buffer / Transductor</span><span class="dg__c">sección de manipulación de datos</span></div><div class="dg__d"><p>Almacena y convierte los datos a intercambiar con el periférico.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:2;--h:185"><div class="dg__cab"><span class="dg__r">Lógica de control</span><span class="dg__c">sección de control y estado</span></div><div class="dg__d"><p>Recibe y genera las señales de control y estado del periférico.</p></div></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__n" data-rol="aviso" style="--i:3;--n:4;--h:32"><div class="dg__cab"><span class="dg__r">Datos externos</span></div></div></div></div><div class="dg__nota"><p><strong>Los 2 tipos de comunicación del módulo</strong></p><ul><li><strong>Hacia el bus</strong> (con la CPU y la memoria): interpretar las órdenes de la CPU y transmitirlas al periférico · transferir datos con CPU y memoria · informar el estado del periférico</li><li><strong>Hacia el periférico</strong>: transferir datos, incluida la adaptación eléctrica · controlar y temporizar · almacenar temporalmente (buffer) · detectar errores</li></ul></div><p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 10–13.</p><details class="of__caja"><summary><strong>Como lo dio la cátedra</strong> <span>la fil. 12, con las dos interfaces separadas</span></summary><div class="of__marco"><svg class="of of--ancha" viewBox="0 0 740 400" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Esquema detallado de un módulo de entrada salida: del lado del bus del sistema los registros de datos y de estado y control, que son los recursos visibles a la CPU, y la lógica de E/S; del otro lado la lógica del interfaz al dispositivo externo"> <defs><marker id="of-pta-mod" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="of-pta2" d="M 0 0 L 10 5 L 0 10 z" /></marker></defs> <text class="of-t of-b of-si" x="230" y="26" text-anchor="middle">Interfaz al bus del sistema</text> <text class="of-t of-b of-si" x="560" y="26" text-anchor="middle">Interfaz a dispositivos externos</text> <rect class="of-caja of-h-log" x="130" y="44" width="470" height="300" rx="6" /> <path class="of-punteada" d="M 470 36 L 470 352" /> <path class="of-punteada" d="M 10 206 L 730 206" /> <ellipse class="of-marca" cx="300" cy="128" rx="164" ry="90" /> <rect class="of-caja of-h-mp" x="152" y="68" width="280" height="42" rx="4" /> <text class="of-t of-b" x="292" y="94" text-anchor="middle">Registros de datos</text> <text class="of-t of-num" x="292" y="134" text-anchor="middle">………………</text> <rect class="of-caja of-h-mp" x="152" y="148" width="280" height="42" rx="4" /> <text class="of-t of-b" x="292" y="174" text-anchor="middle">Registros de estado/control</text> <rect class="of-caja of-h-pri" x="300" y="238" width="130" height="96" rx="4" /> <text class="of-t of-b" x="365" y="280" text-anchor="middle">Lógica</text> <text class="of-t of-b" x="365" y="298" text-anchor="middle">de E/S</text> <rect class="of-caja of-h-ext" x="492" y="68" width="92" height="266" rx="4" /> <text class="of-t of-b of-chico" x="538" y="166" text-anchor="middle">Lógica del</text> <text class="of-t of-b of-chico" x="538" y="182" text-anchor="middle">interfaz a</text> <text class="of-t of-b of-chico" x="538" y="198" text-anchor="middle">dispositivo</text> <text class="of-t of-b of-chico" x="538" y="214" text-anchor="middle">externo</text> <text class="of-t of-b of-chico" x="118" y="84" text-anchor="end">Bus de datos</text> <text class="of-t of-b of-chico" x="118" y="262" text-anchor="end">Líneas de</text> <text class="of-t of-b of-chico" x="118" y="278" text-anchor="end">dirección</text> <text class="of-t of-b of-chico" x="118" y="306" text-anchor="end">Líneas de</text> <text class="of-t of-b of-chico" x="118" y="322" text-anchor="end">control</text> <path class="of-fl2" d="M 150 88 L 124 88" marker-end="url(#of-pta-mod)" /> <path class="of-fl2" d="M 150 168 L 124 168" marker-end="url(#of-pta-mod)" /> <path class="of-fl2" d="M 126 272 L 298 272" marker-end="url(#of-pta-mod)" /> <path class="of-fl2" d="M 126 316 L 298 316" marker-end="url(#of-pta-mod)" /> <text class="of-t of-b of-chico" x="614" y="94" text-anchor="start">Datos</text> <text class="of-t of-b of-chico" x="614" y="268" text-anchor="start">Estado</text> <text class="of-t of-b of-chico" x="614" y="312" text-anchor="start">Control</text> <path class="of-fl2" d="M 586 90 L 608 90" marker-end="url(#of-pta-mod)" /> <path class="of-fl2" d="M 608 264 L 586 264" marker-end="url(#of-pta-mod)" /> <path class="of-fl2" d="M 586 308 L 608 308" marker-end="url(#of-pta-mod)" /> <path class="of-fl2" d="M 432 88 L 466 88 L 466 118 L 490 118" marker-end="url(#of-pta-mod)" /> <path class="of-fl2" d="M 430 286 L 490 286" marker-end="url(#of-pta-mod)" /> <path class="of-fl2" d="M 292 192 L 292 234" marker-end="url(#of-pta-mod)" /> <text class="of-t of-b of-si" x="230" y="376" text-anchor="middle">Recursos visibles a la CPU</text> <path class="of-marca" d="M 230 364 L 262 222" /> </svg></div><div class="of__nota"><p>Lo que organiza la figura es <strong>la línea de puntos</strong>: a la izquierda el <strong>interfaz al bus del sistema</strong>, a la derecha el <strong>interfaz a dispositivos externos</strong>. Un módulo de E/S es exactamente eso, el puente entre las dos.</p><p><strong>La línea de puntos y el óvalo son de la cátedra.</strong> El óvalo encierra los <strong>registros de datos</strong> y los de <strong>estado/control</strong>, y está rotulado <em>«Recursos visibles a la CPU»</em>: son los únicos que la CPU direcciona, y por eso son los que aparecen en los ejercicios. La <strong>lógica de E/S</strong> y la <strong>lógica del interfaz</strong> no se ven desde afuera.</p></div><p class="fuentes">Redibujado de: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 12. No es la imagen de la filmina.</p></details></figure>
<!-- diagrama:fin modulo-es -->

### Las 3 técnicas de gestión de la transferencia

Lo que hay que poder contar es **qué hace la CPU en cada una**. Mirá el lazo de
espera primero: es el que explica por qué existen las otras dos.

<motor-leccion escena="es-tres-tecnicas" paso-a-paso></motor-leccion>

<!-- diagrama:inicio tecnicas-es -->
<figure class="dg" data-esquema="tecnicas-es" aria-label="Diagrama: Las 3 técnicas de gestión de la transferencia de E/S"><div class="dg__titulo"><p class="dg__mnemo">La CPU espera, la CPU se entera, o la CPU no interviene.</p></div><div class="dg__parte dg-columnas"><div class="dg__nodos" style="--cols:3"><div class="dg__col dg__n" data-rol="mal" style="--h:2;--i:0"><div class="dg__cab"><span class="dg__col-h">1 · E/S programada con espera de respuesta</span><span class="dg__col-c">la CPU espera ociosa</span></div><div class="dg__d"><p><strong>La CPU interviene en cada dato</strong> y espera ociosa entre uno y otro.</p></div><div class="dg__sub"><div class="dg__n" data-rol="neutro" style="--i:0;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">La CPU envía la orden de E/S al módulo</span></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">La CPU lee el registro de estado</span><span class="dg__c">del módulo de interfaz</span></div></div><div class="dg__n" data-rol="mal" style="--i:2;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">¿Está preparado?</span></div><div class="dg__d"><p><strong>NO → vuelve a leer el estado.</strong> La CPU permanece <strong>ociosa</strong>.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:3;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">SÍ → la CPU transfiere 1 dato</span></div></div><div class="dg__n" data-rol="neutro" style="--i:4;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">¿Quedan datos? SÍ → vuelve al paso 2</span></div></div></div></div><div class="dg__col dg__n" data-rol="aviso" style="--h:32;--i:1"><div class="dg__cab"><span class="dg__col-h">2 · E/S programada administrada por interrupción</span><span class="dg__col-c">la CPU se entera cuando hay dato</span></div><div class="dg__d"><p><strong>La CPU interviene en cada dato</strong>, pero no espera: entre dato y dato puede ejecutar otra tarea.</p></div><div class="dg__sub"><div class="dg__n" data-rol="neutro" style="--i:0;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">La CPU envía la orden READ al módulo</span></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">El módulo pide el dato al periférico</span></div></div><div class="dg__n" data-rol="aviso" style="--i:2;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">El periférico busca el dato</span></div><div class="dg__d"><p><strong>Mientras tanto la CPU sigue con otras tareas.</strong></p></div></div><div class="dg__n" data-rol="neutro" style="--i:3;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">El módulo emite un pedido de interrupción</span></div></div><div class="dg__n" data-rol="neutro" style="--i:4;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">La CPU bifurca al servicio y lee el dato</span></div></div><div class="dg__n" data-rol="neutro" style="--i:5;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">La CPU retorna a la tarea interrumpida</span></div></div></div></div><div class="dg__col dg__n" data-rol="ok" style="--h:145;--i:2"><div class="dg__cab"><span class="dg__col-h">3 · E/S con acceso directo a memoria (DMA)</span><span class="dg__col-c">la CPU no interviene</span></div><div class="dg__d"><p><strong>La CPU NO interviene en la transferencia</strong>: sólo prepara y verifica el resultado.</p></div><div class="dg__sub"><div class="dg__n" data-rol="neutro" style="--i:0;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Fase 1 · Inicialización</span></div><div class="dg__d"><p>La CPU configura el módulo de E/S y el DMAC: <strong>tipo, n.º de bytes y dirección inicial</strong>.</p></div></div><div class="dg__n" data-rol="ok" style="--i:1;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Fase 2 · Ejecución</span></div><div class="dg__d"><p>El DMAC <strong>pide el bus</strong>; la CPU lo libera y se <strong>desconecta lógicamente</strong>; el DMAC actúa como <strong>bus master</strong> y transfiere de a una palabra.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:2;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Fase 3 · Finalización</span></div><div class="dg__d"><p>El DMAC libera el bus e <strong>interrumpe</strong> a la CPU. La CPU verifica el resultado en los <strong>registros internos del DMAC</strong>.</p></div></div></div></div></div></div><p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 24–28, 44–52.</p><details class="of__caja"><summary><strong>Como lo dio la cátedra</strong> <span>la fil. 44: dónde está físicamente el DMAC</span></summary><div class="of__marco"><svg class="of of--ancha" viewBox="0 0 740 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ubicación física del controlador de DMA: la CPU, la memoria, el DMAC y el módulo de entrada salida cuelgan los cuatro de los mismos tres buses, el de datos, el de direcciones y el de control"> <defs><marker id="of-pta-dmac" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="of-pta2" d="M 0 0 L 10 5 L 0 10 z" /></marker></defs> <ellipse class="of-marca" cx="372" cy="58" rx="72" ry="40" /> <rect class="of-caja of-h-cpu" x="40" y="32" width="104" height="52" rx="4" /> <text class="of-t of-b" x="92" y="64" text-anchor="middle">CPU</text> <rect class="of-caja of-h-mp" x="180" y="32" width="104" height="52" rx="4" /> <text class="of-t of-b" x="232" y="64" text-anchor="middle">Memoria</text> <rect class="of-caja of-h-cac" x="320" y="32" width="104" height="52" rx="4" /> <text class="of-t of-b" x="372" y="64" text-anchor="middle">DMAC</text> <rect class="of-caja of-h-ext" x="460" y="32" width="104" height="52" rx="4" /> <text class="of-t of-b" x="512" y="64" text-anchor="middle">E/S</text> <path class="of-bus" d="M 24 138 L 560 138 L 560 130 L 586 150 L 560 170 L 560 162 L 24 162 L 24 170 L 0 150 L 24 130 Z" /> <text class="of-t of-b of-chico" x="600" y="155" text-anchor="start">Bus de datos</text> <path class="of-bus" d="M 24 194 L 560 194 L 560 186 L 586 206 L 560 226 L 560 218 L 24 218 L 24 226 L 0 206 L 24 186 Z" /> <text class="of-t of-b of-chico" x="600" y="211" text-anchor="start">Bus de direcciones</text> <path class="of-bus" d="M 24 250 L 560 250 L 560 242 L 586 262 L 560 282 L 560 274 L 24 274 L 24 282 L 0 262 L 24 242 Z" /> <text class="of-t of-b of-chico" x="600" y="267" text-anchor="start">Bus de control</text> <path class="of-pata" d="M 64 84 L 64 138" /> <path class="of-pata" d="M 90 84 L 90 194" /> <path class="of-pata" d="M 116 84 L 116 250" /> <path class="of-pata" d="M 204 84 L 204 138" /> <path class="of-pata" d="M 230 84 L 230 194" /> <path class="of-pata" d="M 256 84 L 256 250" /> <path class="of-pata" d="M 344 84 L 344 138" /> <path class="of-pata" d="M 370 84 L 370 194" /> <path class="of-pata" d="M 396 84 L 396 250" /> <path class="of-pata" d="M 484 84 L 484 138" /> <path class="of-pata" d="M 510 84 L 510 194" /> <path class="of-pata" d="M 536 84 L 536 250" /> <text class="of-t of-b of-si" x="330" y="306" text-anchor="start">Flujo de datos</text> <path class="of-marca" d="M 326 300 L 230 218" /> </svg></div><div class="of__nota"><p><strong>La cátedra no da ninguna figura que compare las tres técnicas.</strong> Las fil. 24 a 28 son <strong>texto</strong>: la lista de las 3 estrategias, y después la secuencia de pasos de cada una escrita en palabras. La comparación de arriba es un armado de este sitio sobre ese texto.</p><p>Lo que las filminas <strong>sí dibujan</strong> para este tema es esto: dónde queda el <strong>DMAC</strong>. Y el dibujo es la explicación: la CPU, la memoria, el DMAC y el módulo de E/S <strong>cuelgan los cuatro de los mismos tres buses</strong>. Por eso el DMAC puede hablar con la memoria sin pasar por la CPU, y por eso le tiene que <strong>pedir el bus</strong>.</p><p><strong>El óvalo y «Flujo de datos» son de la cátedra.</strong></p></div><p class="fuentes">Redibujado de: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 44. No es la imagen de la filmina.</p></details></figure>
<!-- diagrama:fin tecnicas-es -->

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 10–13 (módulo) y fil. 24–28, 44–52 (técnicas).</p>

## Ventajas y desventajas o comparaciones

### E/S programada con espera vs. administrada por interrupción

| | **Con espera de respuesta** | **Administrada por interrupción** |
|---|---|---|
| **¿Interviene la CPU en cada dato?** | Sí | Sí |
| **Lazo de comprobación de estado** | Sí: la CPU consulta hasta que el periférico se pone "preparado" | **No**: el módulo avisa con un pedido de interrupción |
| **CPU mientras el periférico no está listo** | **Ociosa** (no deseable) | **Puede seguir ejecutando otra tarea** |
| **Eficiencia** | Menor | **Más eficiente** |

**En general:** las operaciones de E/S administradas por interrupción son más
eficientes que las programadas con espera, pero **ambas técnicas requieren la
intervención directa de la CPU**. Al tener que intervenir la CPU en la
transferencia de los datos se presentan **2 problemas**:

- La **velocidad de transferencia depende de la capacidad de la CPU** de atender
  estas tareas. Aunque la CPU es muy rápida, puede ser que en determinadas
  circunstancias **no sea capaz de administrar varias transferencias
  simultáneamente**.
- La CPU **puede permanecer ocupada mucho tiempo** durante la operación, sin
  poder hacer otras tareas.

Además, **si el volumen de datos a transferir es grande, el tiempo de ocupación
de la CPU crece también**.

### Puerto serie vs. puerto paralelo

Ver la tabla en [Tipos de puerto de E/S](#tipos-de-puerto-de-es): el paralelo
transfiere n bits simultáneamente pero es **bastante costoso** por el cableado;
el serie requiere un **cable sencillo, de costo mucho menor**, a cambio de tener
que serializar los datos.

### E/S memory-mapped vs. espacio separado

| | **Memory-mapped** | **Espacio separado (Intel)** |
|---|---|---|
| **Espacio de direcciones** | Único, compartido con memoria | Diferentes espacios |
| **Instrucciones** | **No hay** específicas: las mismas de movimiento a memoria (`MOV`) | **Sí**, específicas de E/S (`IN`, `OUT`) |
| **Señales de control adicionales** | No hace falta distinguir | **Sí**: el bus de direcciones es compartido, hay que identificar si el acceso es a memoria o a E/S |
| **Comportamiento de los registros** | Idéntico a una memoria de lectura/escritura | Un mapa de direcciones aparte |

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 15–16, 20–23, 25–27, 33.</p>

## Ejemplo del curso

La teoría analiza el comportamiento de la CPU en transferencias de E/S en **2
casos**: un periférico lento (impresora) y uno rápido (disco). Para ambos se
compara **espera de respuesta** contra **administrada por interrupción**.

### Datos de la CPU

- Reloj de **200 MHz** → período del reloj = **5 ns**.
- En promedio necesita **2 ciclos de reloj por instrucción**; este parámetro se
  conoce como **CPI**, en este caso CPI = 2.
- Ciclo de instrucción = 2 × 5 ns = **10 ns = 10⁻⁸ s**.
- N.º de instrucciones por segundo = 1 / 10⁻⁸ = **100 millones de instrucciones
  por segundo (100 MIPS)**.

### Caso 1 — Transferencia a una impresora (periférico lento)

Imprimir (operación de salida) un archivo de **10 Kbytes** en una impresora láser
de **20 páginas por minuto**. Estimando 1 página = 3.000 caracteres y 1 carácter
= 1 byte:

- 20 ppm × 3.000 car/pág = **60.000 caracteres por minuto**
- Vt = 60.000 car/min ÷ 60 s = 1.000 car/s = **1 Kbyte/s**

**a) Con espera de respuesta.** La CPU entra en un bucle y envía un nuevo byte
cada vez que la impresora está preparada para recibirlo. A 1 Kbyte/s, para 10
Kbytes:

> **Tiempo total de transferencia = 10 s.**
> **La CPU está ocupada con la operación de E/S durante 10 s.**
> Como la velocidad de la CPU es de 100 MIPS, en ese tiempo podría haber
> ejecutado **1.000 millones de instrucciones**.

**b) Administrada con interrupciones.** La impresora genera una interrupción cada
vez que está preparada para recibir un nuevo byte. Si la gestión de la
interrupción —que se llama **ATI**— requiere **10 instrucciones** (entre las que
se incluyen salvar contexto, comprobar estado, transferir byte, restaurar
contexto y retornar):

> Para transferir 10 Kbytes se requiere ejecutar **10.000 veces la ATI**.
> Tiempo = 10.000 × 10 instr × 10⁻⁸ s = 10⁻³ s
> **La CPU está ocupada con la operación de E/S durante 0,001 s.**

**Conclusiones del caso 1.** La transferencia dura 10 segundos, porque es el
tiempo que tarda la impresora en imprimir los 10.000 caracteres. Pero el tiempo
de **uso de la CPU** es 10 s con espera contra 0,001 s por interrupción: **la E/S
por interrupciones reduce en 10.000 veces el tiempo que la CPU está ocupada**
gestionando la impresora, y por lo tanto **es mucho más eficiente**.

### Caso 2 — Transferencia a un disco (periférico rápido)

Transferir un archivo de **10 Mbytes** de memoria a disco. El disco posee una
velocidad de transferencia de **10 MB/s** (1 byte cada 10⁻⁷ s, o 100 ns) →
**tiempo total de transferencia = 1 segundo**.

**a) Con espera de respuesta.**

> **Tiempo total de transferencia = 1 s para 10 Mbytes.**
> **La CPU está ocupada durante 1 s.** A 100 MIPS, en ese tiempo podría haber
> ejecutado **100 millones de instrucciones**.

**b) Administrada con interrupciones.** Con la misma ATI de 10 instrucciones:

> Para transferir 10 Mbytes hay que ejecutar **10⁷ veces la ATI**.
> Tiempo = 10⁷ × 10 instr × 10⁻⁸ s = **1 s**.
> **La CPU está ocupada durante 1 s.**

**Conclusiones del caso 2.** La transferencia dura 1 segundo porque es lo que
tarda el disco en transferir los 10 Mbytes. Pero ahora **no hay diferencia entre
las 2 técnicas**: en ambas la CPU está ocupada 1 segundo, el **100 % del
tiempo**. Y **si la velocidad del dispositivo fuera mayor, la CPU no podría
hacerla.**

!!! tip "Para qué sirve este ejemplo en el final"
    Con periféricos **lentos**, la E/S por interrupción es dramáticamente mejor
    que la espera. Con periféricos **rápidos**, las dos técnicas se igualan y
    saturan la CPU. Ése es el argumento con el que la teoría justifica la
    existencia del [DMA](dma.md).

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 34–43.</p>

### El PIO y el protocolo Centronics (Práctica 2)

La **Práctica 2 resuelta** trabaja la E/S **mediante consulta de estado** sobre el
simulador **VonSim**, con el **PIO** —puerto paralelo programable— y una
impresora. **El final no toma assembly**, así que acá va sólo lo conceptual.

#### Registros del PIO

| Registro | Dirección | Rol |
|---|---|---|
| **PA** | `30h` | **Puerto A** — datos. En el dispositivo "Llaves y Luces", **las llaves se conectan al puerto PA** |
| **PB** | `31h` | **Puerto B** — datos. **Las luces se conectan al puerto PB** |
| **CA** | `32h` | **Control del puerto A**: configura cada bit como entrada o salida |
| **CB** | `33h` | **Control del puerto B** |

El patrón que se repite en todos los ejercicios: **primero se escribe el registro
de control** —`0` para configurar el puerto como salida, `0FFh` como entrada— y
**después se lee (`IN`) o escribe (`OUT`) el registro de datos**. Es exactamente
la distinción entre **registros de control** y **registros de datos** de la
teoría.

#### El protocolo Centronics

> *El protocolo Centronics sirve para indicarle a la impresora cuándo se está
> enviando un carácter a imprimir.*

**Usa 3 señales:**

| Señal | Sentido | Función |
|---|---|---|
| **data** | **Salida** | El carácter a imprimir. *Para simplificar, la línea de data se muestra directamente con el carácter a enviar; en la realidad **data consta de 8 líneas de 1 bit que representan el código ASCII** del carácter* |
| **strobe** | **Salida** | Indica que **hay un carácter para imprimir**, mediante un **flanco ascendente** —cuando la señal cambia de 0 a 1— |
| **busy** | **Entrada** | Indica si la impresora **está ocupada** |

**Secuencia para enviar un carácter:**

1. **Esperar que la impresora esté libre** (`busy = 0`).
2. **Poner el carácter en la señal de data.**
3. **Indicar que hay un carácter para imprimir generando un flanco ascendente en
   strobe.**

> **La impresora sólo imprime cuando está disponible (busy es 0) *y* recibe una
> señal de flanco ascendente en la línea de strobe. Si no se cumple alguna de
> estas condiciones, la impresora ignora la línea de data.**

!!! question "Las dos preguntas conceptuales del ejercicio"
    **¿Por qué no se imprimen todos los caracteres de "holaa"?** Sólo se imprime
    **"oaa"**: la **"h" no se imprime porque no se genera el flanco ascendente del
    strobe**, y la **"l" no se imprime porque la impresora está ocupada** y no ve
    el flanco ascendente.

    **¿No alcanzaría sólo con busy?** No. **Cuando hay 2 o más letras iguales
    consecutivas** —el caso de "aa"—, **sin una señalización que le indique a la
    impresora que hay un nuevo valor, imprimiría sólo una vez ese valor y no se
    enteraría de que el siguiente debe imprimirse**. Por eso hace falta el strobe.

#### Consulta de estado (polling) en concreto

El ejercicio del bit `busy` es la implementación literal de la
[E/S programada con espera](#1-es-programada-y-espera-de-respuesta): en vez de
informar "Ocupada" y terminar, el programa **entra en un lazo leyendo PA y
aislando el bit de busy, y sólo sale cuando vale 0**. Ése es el *"vuelve al paso
1"* de la secuencia teórica.

!!! warning "Las prácticas usan VonSim, la teoría usa MSX88"
    Las teorías de cátedra (clase 2 y su anexo) están escritas sobre el simulador
    **MSX88**, mientras que las **prácticas resueltas 2, 3 y 4 (AC24/AC25) usan
    VonSim y WinMIPS64**. Las direcciones de los registros del PIC coinciden entre
    ambos, pero **si un enunciado viejo menciona MSX88 y uno nuevo VonSim, están
    hablando del mismo modelo de máquina con distinta herramienta**.

    Los tres, con qué dispositivos trae cada uno y en qué se diferencian, están
    juntos en [Los 3 simuladores](../simuladores.md).

<p class="fuentes">Fuente: <code>Prácticas/Practica 2 - E_S - Resolución - AC25.pdf</code>, p. 1–4.</p>

## Repaso de este tema

Terminaste de leer. Ahora **producí**, que es lo que se evalúa:

<ul class="pract-repaso">
  <li><a href="../../practica/conceptos/?tema=entrada-salida">Armá la respuesta de Entrada/Salida</a></li>
  <li><a href="../../practica/conceptos/?tema=entrada-salida">Ordená sus secuencias</a></li>
  <li><a href="../../practica/quiz/?tema=entrada-salida">Quiz conceptual</a></li>
  <li><a href="../../practica/juego/?tema=entrada-salida">Contrarreloj sólo de este tema</a></li>
  <li><a href="../../practica/fichas/?tema=entrada-salida">Fichas de recuperación activa</a></li>
</ul>

## Preguntas de final sobre este tema

[:material-help-box: Ver el banco de preguntas de Entrada/Salida](../finales/temas/entrada-salida.md)

## Fuentes citadas

- `Teorías/03 Arq clase3 EntradaSalida.pdf` — 65 filminas. Fuente primaria del
  tema.
- `Prácticas/Practica 2 - E_S - Resolución - AC25.pdf` — p. 1–4. Registros del PIO,
  protocolo Centronics (busy / strobe / data) y consulta de estado.

**Referencias que da la propia cátedra** (fil. 65): W. Stallings, 5.ª ed.,
capítulo 6; `http://www.pcguide.com/ref/mbsys/res/irq/func.htm`.

<!-- stallings:inicio entrada-salida -->
<details class="st__det"><summary><strong>Dónde leer esto en Stallings</strong> <span>(1 capítulo)</span></summary><section class="st" data-tema="entrada-salida"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 7</span><span class="st__ct">Entrada/salida</span><span class="st__cp">pp. 207–252</span></p><ul class="st__secs"><li><span class="st__num">7.1</span><span class="st__t">Dispositivos externos</span><span class="st__p">p.&nbsp;209</span></li><li><span class="st__num">7.2</span><span class="st__t">Módulos de E/S</span><span class="st__p">p.&nbsp;210</span></li><li><span class="st__num">7.3</span><span class="st__t">E/S programada</span><span class="st__p">p.&nbsp;217</span></li><li><span class="st__num">7.4</span><span class="st__t">E/S mediante interrupciones</span><span class="st__p">p.&nbsp;221</span></li><li><span class="st__num">7.6</span><span class="st__t">Canales y procesadores de E/S</span><span class="st__p">p.&nbsp;235</span></li><li><span class="st__num">7.7</span><span class="st__t">La interfaz externa: FireWire e InfiniBand</span><span class="st__p">p.&nbsp;237</span></li></ul><p class="st__nota">Las <strong>tres técnicas de gestión</strong> son 7.3, 7.4 y 7.5 en ese orden, y el libro las compara igual que la clase 3. La estructura interna del módulo de E/S es 7.2.</p></div></section></details>
<!-- stallings:fin entrada-salida -->
