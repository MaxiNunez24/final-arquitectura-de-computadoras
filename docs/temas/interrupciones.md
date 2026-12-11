# Interrupciones

<!-- audio:inicio interrupciones -->
<div class="audio" data-slug="interrupciones"><p class="audio__cab"><strong>Escuchar esta ficha</strong><span class="audio__dur">17:27</span></p><audio class="audio__el" controls preload="none" src="/final-arquitectura-de-computadoras/audio/interrupciones.mp3"></audio><script type="application/json" class="audio__datos">{"slug": "interrupciones", "capitulos": [{"t": 0.0, "titulo": "Interrupciones"}, {"t": 1.95, "titulo": "Definición"}, {"t": 53.08, "titulo": "Desarrollo"}, {"t": 496.46, "titulo": "Diagrama"}, {"t": 638.25, "titulo": "Ventajas y desventajas o comparaciones"}, {"t": 680.73, "titulo": "Ejemplo del curso"}, {"t": 990.67, "titulo": "Repaso de este tema"}, {"t": 996.19, "titulo": "Preguntas de final sobre este tema"}, {"t": 1002.45, "titulo": "Fuentes citadas"}], "anexo": [{"id": "ac-tabla-1", "tipo": "tabla", "cols": ["Tipo", "Descripción", "Ejemplos"]}, {"id": "ac-tabla-2", "tipo": "tabla", "cols": ["Opción", "Mecanismo", "Características"]}, {"id": "ac-tabla-3", "tipo": "tabla", "cols": ["Registro", "Función"]}, {"id": "ac-tabla-4", "tipo": "tabla", "cols": ["Opción 1 — línea por interrupción", "Opción 2 — polling", "Opción 3 — vectorizada (PIC)"]}, {"id": "ac-tabla-5", "tipo": "tabla", "cols": ["Externas (interrupt request)", "Internas (trap / excepción)"]}, {"id": "ac-tabla-6", "tipo": "tabla", "cols": ["Enmascarables", "No enmascarables"]}, {"id": "ac-formula-1", "tipo": "formula", "texto": "RAM): 0000–03FF (= 1024 bytes)."}, {"id": "ac-tabla-7", "tipo": "tabla", "cols": ["Tipo", "Servicio"]}, {"id": "ac-tabla-8", "tipo": "tabla", "cols": ["Línea", "Fuente"]}, {"id": "ac-tabla-9", "tipo": "tabla", "cols": ["Dirección", "Registro"]}, {"id": "ac-tabla-10", "tipo": "tabla", "cols": ["Dir", "Registro", "Función", "Ejemplo y qué significa"]}, {"id": "ac-tabla-11", "tipo": "tabla", "cols": ["Dispositivos habilitados", "IMR"]}]}</script><details class="audio__anexo"><summary><strong>Anexo</strong> <span>lo que el audio no puede leer (12 cosas)</span></summary><ol class="audio__lista"><li><a class="audio__nx" href="#ac-tabla-1">Tabla 1</a><span class="audio__que">Tipo · Descripción · Ejemplos</span><span class="audio__donde">Origen de las interrupciones</span></li><li><a class="audio__nx" href="#ac-tabla-2">Tabla 2</a><span class="audio__que">Opción · Mecanismo · Características</span><span class="audio__donde">Identificación del origen con múltiples fuentes</span></li><li><a class="audio__nx" href="#ac-tabla-3">Tabla 3</a><span class="audio__que">Registro · Función</span><span class="audio__donde">El PIC — Controlador Programable de Interrupciones</span></li><li><a class="audio__nx" href="#ac-tabla-4">Tabla 4</a><span class="audio__que">Opción 1 — línea por interrupción · Opción 2 — polling · Opción 3 — vectorizada (PIC)</span><span class="audio__donde">Las 3 opciones para identificar el origen del pedido</span></li><li><a class="audio__nx" href="#ac-tabla-5">Tabla 5</a><span class="audio__que">Externas (interrupt request) · Internas (trap / excepción)</span><span class="audio__donde">Interrupciones por hardware externas vs. internas (trap)</span></li><li><a class="audio__nx" href="#ac-tabla-6">Tabla 6</a><span class="audio__que">Enmascarables · No enmascarables</span><span class="audio__donde">Enmascarables vs. no enmascarables</span></li><li><a class="audio__nx" href="#ac-formula-1">Fórmula 1</a><span class="audio__que"><code>RAM): 0000–03FF (= 1024 bytes).</code></span><span class="audio__donde">Interrupciones del i8086</span></li><li><a class="audio__nx" href="#ac-tabla-7">Tabla 7</a><span class="audio__que">Tipo · Servicio</span><span class="audio__donde">Interrupciones del MSX88</span></li><li><a class="audio__nx" href="#ac-tabla-8">Tabla 8</a><span class="audio__que">Línea · Fuente</span><span class="audio__donde">Interrupciones del MSX88</span></li><li><a class="audio__nx" href="#ac-tabla-9">Tabla 9</a><span class="audio__que">Dirección · Registro</span><span class="audio__donde">Interrupciones del MSX88</span></li><li><a class="audio__nx" href="#ac-tabla-10">Tabla 10</a><span class="audio__que">Dir · Registro · Función · Ejemplo y qué significa</span><span class="audio__donde">Función de cada registro del PIC, con ejemplos</span></li><li><a class="audio__nx" href="#ac-tabla-11">Tabla 11</a><span class="audio__que">Dispositivos habilitados · IMR</span><span class="audio__donde">Cómo se enmascara: la tabla de configuración</span></li></ol></details></div>
<!-- audio:fin interrupciones -->

## Definición

En condiciones "normales" la CPU lee y ejecuta una instrucción a continuación de
la otra de manera ininterrumpida (el "bucle interno del ciclo de instrucción").

**Una interrupción es un mecanismo que permite alterar ese proceso de "ejecución
normal" de la CPU.** Permite que la CPU suspenda la tarea que está haciendo y
responda a una solicitud de atención para resolver (ejecutar) otra tarea —el
**servicio de la interrupción**—. Una vez completado el servicio, el procesador
retoma la tarea suspendida en el punto donde se detuvo, de una manera similar al
llamado a subrutina.

El procesador conmuta de una tarea en ejecución a otra por efecto de la presencia
de un evento. Por lo tanto se requieren **3 acciones**:

1. **Detener (suspender)** la tarea que está ejecutando el procesador —suspender,
   no terminar ni abortar—.
2. **Bifurcar (saltar)** a otra tarea asociada a la solicitud de interrupción
   (el servicio de interrupción).
3. **Restablecer** la tarea suspendida en las condiciones en las que se
   encontraba en el momento en que se la detuvo.

<p class="fuentes">Fuente: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 3–4.</p>

## Desarrollo

### Operación de una interrupción, paso a paso

1. La CPU recibe, mientras está ejecutando una tarea, un **pedido de
   interrupción**.
2. La CPU **salva todo o parte del estado** de la CPU correspondiente a la tarea
   a ser suspendida. Al menos salva el **Contador de Programa (PC)** y el
   **registro de estado (PSW)**, típicamente en la **pila del sistema**. Lo hace
   porque los necesita para restaurar la tarea suspendida.
3. La CPU busca, en un área de memoria definida, la dirección de comienzo (el
   **"vector"**) del servicio de la interrupción, y comienza a ejecutar dicho
   servicio.
4. Cuando termina el servicio tiene que retornar al programa interrumpido,
   mediante una instrucción especial de **Retorno de Interrupción (RTI)**.
5. La ejecución de RTI **desapila exactamente lo apilado** cuando atendió la
   interrupción. Como mínimo recupera el PC y el PSW, y así retoma la tarea
   suspendida en el punto en que fue interrumpida.

<!-- practica:inicio INL-INT-01 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-INT-01"></div>
<script type="application/json" id="in-INL-INT-01">{"items":[{"id":"INL-INT-01","tema":"interrupciones","tema_nombre":"Interrupciones","consigna":"Recién leíste los 5 pasos. ¿Qué salva la CPU como mínimo, y dónde?","opciones":[{"texto":"Todos los registros del procesador, en el área de vectores.","explicacion":"Guardar todos los registros es una de las 2 estrategias posibles, no el mínimo. Y el área de vectores guarda direcciones de servicios, no el estado."},{"texto":"El PC y el registro de estado (PSW), típicamente en la pila del sistema.","explicacion":"Correcto. La teoría dice «al menos salva el PC y el PSW». Los necesita para restaurar la tarea suspendida."},{"texto":"Sólo el PC, porque el PSW lo reconstruye el servicio.","explicacion":"El PSW también se salva: sin él no se puede restaurar el estado en que estaba la tarea."},{"texto":"El vector de la interrupción, para saber a dónde volver.","explicacion":"El vector indica a dónde IR, no a dónde volver. La dirección de retorno es el PC apilado."}],"correctas":[1],"fuente":"Teorías/02 Arq clase2 Interrupciones.pdf, fil. 6–7."}],"temas":[]}</script>
<!-- practica:fin INL-INT-01 -->

### Origen de las interrupciones

El origen de una interrupción es la ocurrencia de un evento que requiere la
intervención de la CPU. Existen 2 tipos de eventos:

| Tipo | Descripción | Ejemplos |
|---|---|---|
| **Interno** | Situación producida dentro del sistema de cómputo | error asociado a la ejecución de una instrucción, desbordamiento aritmético (*overflow*), división por cero, temporizados propios del sistema, fallo del hardware, error de paridad en la memoria, pérdida de energía |
| **Externo** | Asociado a operaciones de E/S con periféricos | finalización de una transferencia, error en la transferencia, dispositivo indisponible |

### Clasificación de las interrupciones

**Según se puedan ignorar o no** —principalmente asociado a la prioridad que
tienen—:

- **No enmascarables:** no pueden ser ignoradas, se atienden indefectiblemente.
  Están asociadas a eventos críticos, peligrosos o de alta prioridad.
- **Enmascarables:** pueden ser eventualmente "ignoradas". El procesador permite
  realizar algunas acciones que inhiben su atención. Generalmente están asociadas
  a operaciones menos críticas, por ejemplo de E/S.

**Según la forma en que se invocan:**

- **Por hardware:** generadas por señales físicas asociadas a eventos externos o
  internos.
    - **Externas** (*interrupt request*). El origen proviene típicamente de
      dispositivos conectados al subsistema de E/S. Se consideran las
      "verdaderas" interrupciones porque son **aleatorias** en relación al
      proceso en ejecución: pueden ocurrir en cualquier instante de tiempo. El
      sistema tiene que ser capaz de manejar estos eventos externos "no
      planeados" o **asincrónicos**. Pueden o no estar relacionadas con el
      proceso en ejecución en ese momento.
    - **Internas** (*trap* o **excepciones**). Son señales creadas dentro del
      sistema de cómputo en respuesta a situaciones propias del proceso en
      ejecución y **no vinculadas con operaciones de E/S**; por tal motivo **no
      son estrictamente aleatorias**. Eventos que producen un trap: condiciones
      excepcionales (overflow en la ALU de punto flotante), fallas de programa
      (tratar de ejecutar una instrucción no definida), fallas de hardware (error
      de paridad de memoria), accesos no alineados o a zonas de memoria
      protegidas.
- **Por software** (*software interrupt*): son instrucciones explícitas con
  efecto similar a una interrupción por hardware. Como normalmente el **SO
  administra los servicios de las interrupciones**, permiten invocar los
  servicios del SO asociados a ellas —en otras palabras, son "llamadas" a
  funciones del SO—. El SO define los lugares donde se cargan los servicios; el
  usuario no conoce a priori esos lugares, pero los usa invocándolos a través de
  las interrupciones que maneja el SO.

!!! note "Por qué hacen falta las interrupciones por software"
    Hay sistemas que no permiten hacer una llamada directa a una función del SO
    por estar en una zona reservada. Sin este mecanismo, cuando se necesita
    administrar una tarea por interrupción habría que: **(1)** escribir el
    servicio uno mismo —bastante complicado—, o **(2)** buscar entre todas las
    llamadas a funciones del BIOS y el SO la que se necesita y reemplazar en el
    código la dirección de esa función invocada —también muy complicado—.

<!-- practica:inicio INL-INT-02 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-INT-02"></div>
<script type="application/json" id="in-INL-INT-02">{"items":[{"id":"INL-INT-02","tema":"interrupciones","tema_nombre":"Interrupciones","consigna":"¿Cuáles de estas afirmaciones sobre la clasificación son correctas?","opciones":[{"texto":"Las externas por hardware son aleatorias respecto del proceso en ejecución.","explicacion":"Correcto. Por eso la teoría las llama las «verdaderas» interrupciones: son asincrónicas."},{"texto":"Las no enmascarables son siempre internas.","explicacion":"Enmascarable o no es independiente de si el origen es interno o externo."},{"texto":"Los trap no son estrictamente aleatorios porque dependen del proceso en ejecución.","explicacion":"Correcto. Son señales creadas dentro del sistema, no vinculadas a operaciones de E/S."},{"texto":"Las interrupciones por software las genera el PIC.","explicacion":"Son instrucciones explícitas del programa. El PIC administra pedidos externos de periféricos."}],"correctas":[0,2],"fuente":"Teorías/02 Arq clase2 Interrupciones.pdf, fil. 21–31."}],"temas":[]}</script>
<!-- practica:fin INL-INT-02 -->

### Interrupciones múltiples y prioridades

La necesidad de administrar eventos de distinto origen requiere, en la mayor
parte de los casos, administrar varias interrupciones. Dado su origen diverso,
hay algunas más importantes que otras: las más importantes deben tener mayor
**prioridad**. Cuanto mayor sea su prioridad, mayor es la urgencia para ser
atendida, **incluso si hay una interrupción en curso**.

=== "Igual prioridad"

    Se procesan **en el orden en que llegan**.

    - Cuando llega una interrupción y es atendida, se **inhabilita el resto de
      las interrupciones de igual o menor nivel** de prioridad.
    - Si llega una nueva interrupción, quedará **pendiente**.
    - El procesador ejecuta el servicio de la interrupción atendida.
    - Al finalizar el servicio se habilitan nuevamente las interrupciones.
    - La interrupción pendiente será atendida.

=== "Distinta prioridad"

    Las de mayor prioridad **pueden interrumpir** a las de menor prioridad. La
    inversa no vale.

    - Una interrupción de prioridad más alta puede interrumpir en cualquier
      momento a una de prioridad menor.
    - Cuando se ha gestionado la de prioridad más alta, el procesador **vuelve a
      las interrupciones previas** (de menor prioridad).
    - Terminadas todas las rutinas de gestión de interrupciones, se retoma el
      programa del usuario.

<!-- practica:inicio INL-INT-03 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-INT-03"></div>
<script type="application/json" id="in-INL-INT-03">{"items":[{"id":"INL-INT-03","tema":"interrupciones","tema_nombre":"Interrupciones","consigna":"Con IGUAL prioridad, llega un pedido mientras se atiende otro. ¿Qué pasa?","opciones":[{"texto":"Interrumpe al servicio en curso.","explicacion":"Eso pasa sólo si la que llega es de MAYOR prioridad."},{"texto":"Se descarta.","explicacion":"Se inhabilitan las de igual o menor nivel, pero el pedido no se pierde: queda pendiente."},{"texto":"Queda pendiente y se atiende al terminar el servicio en curso.","explicacion":"Correcto. Con igual prioridad se procesan en el orden en que llegan."},{"texto":"Se atiende en paralelo en otro núcleo.","explicacion":"La teoría no plantea eso: es un único procesador atendiendo de a una."}],"correctas":[2],"fuente":"Teorías/02 Arq clase2 Interrupciones.pdf, fil. 21–31."}],"temas":[]}</script>
<!-- practica:fin INL-INT-03 -->

### Tratamiento: las 7 acciones de la gestión

El uso de interrupciones requiere la gestión ordenada de estas acciones básicas:

1. Detectar el pedido de interrupción.
2. Detener la tarea que se estaba ejecutando.
3. Salvar el estado de la tarea que se estaba ejecutando.
4. Obtener la dirección de comienzo del servicio de la interrupción y bifurcar a
   dicho servicio.
5. Ejecutar el servicio de la interrupción.
6. Retornar y restaurar el estado en que estaba la tarea interrumpida.
7. Continuar con la ejecución normal de la tarea interrumpida, en el punto en el
   que se detuvo.

#### 1. Detección del pedido: la fase de interrupción del ciclo de instrucción

El procesador **examina la presencia de interrupciones en cada ciclo de
instrucción**. El ciclo de instrucción, que podía interpretarse como un bucle de
ejecución interna, infinito, compuesto por 2 fases —**captación** de la
instrucción y **ejecución**—, se modifica agregando una tercera: la **fase de
gestión de interrupciones**, que determina la presencia o ausencia de pedido.

La presencia de un pedido se manifiesta mediante una o más **señales discretas
(bits)** comúnmente llamadas **bandera** o *flag*, que la CPU examina. El estado
de estos flags asociados a interrupciones está en algún **registro especial de la
CPU**. Dependiendo del estado 0 o 1 del flag se tienen 2 posibles caminos.

#### 2. Almacenamiento del proceso a ser interrumpido

- Si **no hay** pedido pendiente (flag inactivo), se inicia el ciclo de captación
  de la siguiente instrucción (proceso "normal" de ejecución).
- Si **hay** algún pedido pendiente, el procesador guarda en la pila del sistema
  el "estado del proceso". Existen **2 estrategias de guardado**:
    - Guardar sólo la próxima instrucción a ejecutar y algún registro crítico
      (por ejemplo el registro de estado).
    - Guardar **todos** los registros del procesador.

El objetivo de esta operación es restablecer el estado del procesador al terminar
el servicio de la interrupción.

#### 3. Bifurcación al servicio de la interrupción

Obtiene la dirección donde comienza la rutina de la interrupción y **carga el PC
con este valor**, bifurcando así al servicio. En general se dispone de un **área
de memoria reservada** donde están estas direcciones —son varias, porque el
procesador es capaz de atender varias interrupciones y habrá una dirección por
interrupción—. Esa área se llama **área de vectores de interrupción**.

### Identificación del origen con múltiples fuentes

Cuando hay múltiples fuentes de interrupción hay varias formas de identificar el
origen del pedido. Las más comunes:

| Opción | Mecanismo | Características |
|---|---|---|
| **1** | 1 señal física de entrada a la CPU **por cada** interrupción | Cada dispositivo que puede provocar interrupción tiene una entrada física conectada directamente a la CPU. Implementación bastante sencilla. Disponer de líneas en la CPU es **costoso**, así que la cantidad se acota normalmente a un número reducido (por ejemplo 3 o 4). Restringida por la cantidad de líneas disponibles. |
| **2** | 1 única señal física para todas + identificación **por software** | La CPU debe "preguntar" a cada dispositivo si produjo el pedido: método de **encuesta** o *polling*. Es básicamente un programa que ejecuta la CPU dentro de los servicios de interrupción. Al ser detección por software, consultar uno por uno a todos los dispositivos lo hace **relativamente lento e ineficiente**. |
| **3** | 1 única señal física para todas + identificación **por hardware** | La CPU recibe a continuación, típicamente a través del **bus de datos**, un número que identifica la fuente: el **vector de la interrupción**. El vector lo provee el periférico que generó el pedido, o algún dispositivo que se ocupe de generarlo según la interrupción a ser atendida. |

### El PIC — Controlador Programable de Interrupciones

La **opción 3** se conoce como **interrupciones vectorizadas**. El escenario es:

- El procesador tiene una **única entrada** de pedido de interrupciones.
- Hay **varios "productores"** de interrupciones.
- Un **dispositivo especial** administra las necesidades propias de la
  interrupción. En la familia Intel se conoce como **Controlador Programable de
  Interrupciones (PIC)**. Se encarga, entre otras cosas, de **generar el vector,
  administrar prioridades y habilitar interrupciones**.

**Diálogo PIC ↔ CPU:**

1. El PIC recibe los pedidos de interrupción, típicamente de periféricos que
   piden atención.
2. El PIC solicita atención a la CPU con la única señal de pedido de interrupción
   **IntR** (*interrupt request*).
3. Cuando la CPU está lista para atender la interrupción, le avisa al PIC
   mediante la señal **IntA** (*interrupt acknowledge*).
4. El PIC genera en el **bus de datos** el número de la interrupción (vector) a
   ser atendida. La CPU lee ese número y busca en la memoria el vector
   correspondiente al servicio de esa interrupción.

**Dado que se hace por hardware, es mucho más rápido.**

**Registros internos del PIC** —tiene 3 principales—:

| Registro | Función |
|---|---|
| **ISR** | Identifica la interrupción **en servicio**. Indica con bit en 1. |
| **IRR** | Contiene los **pedidos** de interrupción provenientes de los periféricos. Indica con bit en 1. |
| **IMR** | Se usa para **habilitar/deshabilitar** los pedidos de interrupción. Enmascara con 1. Esta funcionalidad se conoce como **enmascaramiento de interrupciones**. |

Además tiene los registros **INT0…INT7**, con el vector de cada interrupción.

<p class="fuentes">Fuente: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 6–7, 8–20, 21–31, 32–36, 43.</p>

<!-- practica:inicio INL-INT-04 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-INT-04"></div>
<script type="application/json" id="in-INL-INT-04">{"items":[{"id":"INL-INT-04","tema":"interrupciones","tema_nombre":"Interrupciones","consigna":"¿Cuál de los registros del PIC contiene los PEDIDOS de los periféricos?","opciones":[{"texto":"ISR","explicacion":"El ISR identifica la interrupción EN SERVICIO."},{"texto":"IRR","explicacion":"Correcto. Contiene los pedidos provenientes de los periféricos, e indica con bit en 1."},{"texto":"IMR","explicacion":"El IMR habilita o deshabilita los pedidos: enmascara con 1."},{"texto":"INT0…INT7","explicacion":"Guardan el vector de cada interrupción."}],"correctas":[1],"fuente":"Teorías/02 Arq clase2 Interrupciones.pdf, fil. 43."},{"id":"INL-INT-04","tema":"interrupciones","tema_nombre":"Interrupciones","consigna":"¿En qué orden ocurren IntR e IntA?","opciones":[{"texto":"Primero IntR (el PIC pide), después IntA (la CPU reconoce).","explicacion":"Correcto. Recién tras el IntA el PIC pone el vector en el bus de datos."},{"texto":"Primero IntA, después IntR.","explicacion":"Al revés: la CPU no reconoce algo que todavía no le pidieron."},{"texto":"Son simultáneas, viajan por la misma línea.","explicacion":"Son dos señales distintas y en sentidos opuestos."}],"correctas":[0],"fuente":"Teorías/02 Arq clase2 Interrupciones.pdf, fil. 32–36."}],"temas":[]}</script>
<!-- practica:fin INL-INT-04 -->

## Diagrama

### Ciclo de instrucción con la fase de gestión de interrupciones

<!-- diagrama:inicio ciclo-instruccion-interrupcion -->
<figure class="dg" data-esquema="ciclo-instruccion-interrupcion" aria-label="Diagrama: Ciclo de instrucción con fase de gestión de interrupciones"><div class="dg__titulo"><p class="dg__mnemo">Captar, ejecutar, y recién al final preguntar si hay interrupción. Nunca en medio de una instrucción.</p></div><div class="dg__parte dg-ciclo"><div class="dg__nodos" style="--h0:200;--h1:46"><div class="dg__n" data-rol="neutro" style="--i:0;--n:7;--h:200"><div class="dg__cab"><span class="dg__r">Captar la siguiente instrucción</span><span class="dg__c">fase de captación</span></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:7;--h:220"><div class="dg__cab"><span class="dg__r">Ejecutar la instrucción</span><span class="dg__c">fase de ejecución</span></div></div><div class="dg__n" data-rol="clave" style="--i:2;--n:7;--h:250"><div class="dg__cab"><span class="dg__r">¿Flag de interrupción activo?</span><span class="dg__c">fase de gestión de interrupciones</span></div><div class="dg__d"><p><strong>NO</strong> → sigue con el ciclo normal. <strong>SÍ</strong> → arranca la secuencia de abajo.</p></div></div><div class="dg__n" data-rol="aviso" style="--i:3;--n:7;--h:32"><div class="dg__cab"><span class="dg__r">Salvar el estado del proceso</span><span class="dg__c">en la pila del sistema</span></div><div class="dg__d"><p>Se guarda <strong>al menos el PC y el PSW</strong>. Hay <strong>2 estrategias de guardado</strong>:</p><ul><li>sólo la próxima instrucción más un registro crítico</li><li>todos los registros</li></ul></div></div><div class="dg__n" data-rol="aviso" style="--i:4;--n:7;--h:32"><div class="dg__cab"><span class="dg__r">Buscar el vector y cargarlo en el PC</span><span class="dg__c">área de vectores de interrupción</span></div></div><div class="dg__n" data-rol="aviso" style="--i:5;--n:7;--h:32"><div class="dg__cab"><span class="dg__r">Ejecutar el servicio de la interrupción</span></div></div><div class="dg__n" data-rol="aviso" style="--i:6;--n:7;--h:32"><div class="dg__cab"><span class="dg__r">RTI — desapilar exactamente lo apilado</span></div><div class="dg__d"><p>Recupera <strong>como mínimo el PC y el PSW</strong>: retoma la tarea en el punto en que fue interrumpida.</p></div></div></div><p class="dg__vuelta">PARADA o vuelve a captar la siguiente instrucción</p></div><p class="fuentes">Fuente: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 22–23, 26–27.</p><details class="of__caja"><summary><strong>Como lo dio la cátedra</strong> <span>la fil. 23, con el lazo de vuelta dibujado</span></summary><div class="of__marco"><svg class="of of--ancha" viewBox="0 0 770 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ciclo de instrucción con la fase de gestión de interrupciones: inicio, captar la siguiente instrucción, ejecutar la instrucción, preguntar si hay interrupción y, si la hay, pasar al gestor antes de volver a captar"> <defs><marker id="of-pta-ciclo" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="of-pta2" d="M 0 0 L 10 5 L 0 10 z" /></marker></defs> <text class="of-t of-b of-rot" x="225" y="46" text-anchor="middle">Fase de captación</text> <text class="of-t of-b of-rot" x="390" y="46" text-anchor="middle">Fase de ejecución</text> <ellipse class="of-marca" cx="600" cy="118" rx="152" ry="66" /> <rect class="of-caja of-h-cpu" x="20" y="98" width="104" height="42" rx="21" /> <text class="of-t of-b" x="72" y="124" text-anchor="middle">INICIO</text> <rect class="of-caja of-h-mp" x="160" y="82" width="132" height="74" rx="4" /> <text class="of-t of-b" x="226" y="106" text-anchor="middle">Captar la</text> <text class="of-t of-b" x="226" y="124" text-anchor="middle">siguiente</text> <text class="of-t of-b" x="226" y="142" text-anchor="middle">instrucción</text> <rect class="of-caja of-h-mp" x="332" y="92" width="124" height="54" rx="4" /> <text class="of-t of-b" x="394" y="114" text-anchor="middle">Ejecutar la</text> <text class="of-t of-b" x="394" y="132" text-anchor="middle">instrucción</text> <path class="of-caja of-h-pri" d="M 528 118 L 574 86 L 620 118 L 574 150 Z" /> <text class="of-t of-b" x="574" y="124" text-anchor="middle">Int?</text> <rect class="of-caja of-h-cac" x="656" y="94" width="100" height="48" rx="4" /> <text class="of-t of-b" x="706" y="124" text-anchor="middle">GESTOR</text> <rect class="of-caja of-h-dis" x="336" y="196" width="116" height="42" rx="4" /> <text class="of-t of-b" x="394" y="222" text-anchor="middle">PARADA</text> <text class="of-t of-b of-si" x="638" y="80" text-anchor="middle">Sí</text> <text class="of-t of-b of-si" x="556" y="180" text-anchor="end">No</text> <path class="of-fl2" d="M 124 119 L 156 119" marker-end="url(#of-pta-ciclo)" /> <path class="of-fl2" d="M 292 119 L 328 119" marker-end="url(#of-pta-ciclo)" /> <path class="of-fl2" d="M 456 119 L 524 119" marker-end="url(#of-pta-ciclo)" /> <path class="of-fl2" d="M 620 118 L 652 118" marker-end="url(#of-pta-ciclo)" /> <path class="of-fl2" d="M 394 146 L 394 192" marker-end="url(#of-pta-ciclo)" /> <path class="of-fl2" d="M 574 150 L 574 278 L 226 278 L 226 160" marker-end="url(#of-pta-ciclo)" /> <path class="of-fl2" d="M 706 142 L 706 278 L 578 278" /> <text class="of-t of-b of-rot" x="600" y="302" text-anchor="middle">Fase de gestión de interrupciones</text> </svg></div><div class="of__nota"><p>La cátedra lo da como <strong>diagrama de flujo horizontal</strong>, no como lazo: INICIO → captar → ejecutar → <strong>¿Int?</strong> → GESTOR, y de ahí el camino de vuelta a «captar la siguiente instrucción».</p><p>Dos cosas que conviene notar porque el mnemotécnico de arriba las comprime: la <strong>PARADA</strong> cuelga de la fase de ejecución, no del lazo; y <strong>el «No» y la salida del GESTOR van al mismo lugar</strong>, que es exactamente lo que significa que el gestor se intercale sin romper el ciclo.</p><p><strong>El óvalo rojo es de la cátedra</strong>, no de este sitio: así está marcado en la filmina para señalar la fase que se agrega.</p></div><p class="fuentes">Redibujado de: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 23. No es la imagen de la filmina.</p></details></figure>
<!-- diagrama:fin ciclo-instruccion-interrupcion -->

### Estructura y conexionado del PIC

*«Esquematice la estructura interna del PIC»* es de los enunciados que más
aparecen. Mirá primero el diálogo completo —de dónde sale el pedido hasta que
la CPU encuentra el servicio—, que es lo que hay que poder contar, y después
quedate con el esquema para copiarlo.

<motor-leccion escena="pic-dialogo" paso-a-paso></motor-leccion>

<!-- diagrama:inicio pic -->
<figure class="dg" data-esquema="pic" aria-label="Diagrama: Interrupciones vectorizadas con el PIC"><div class="dg__titulo"><p class="dg__mnemo">IRR pide, IMR filtra, ISR atiende. El vector sale del INT y la dirección es el número × 4.</p></div><div class="dg__parte dg-bloques"><div class="dg__nodos"><div class="dg__n" data-rol="aviso" style="--i:0;--n:4;--h:32"><div class="dg__cab"><span class="dg__r">Periféricos</span><span class="dg__c">IR0 … IR7</span></div><div class="dg__d"><p><strong>IR0</strong> · tecla F10 <strong>IR1</strong> · Timer <strong>IR2</strong> · Handshake <strong>IR3</strong> · DMA <strong>IR4 … IR7</strong> · no usadas</p></div></div><span class="dg__flecha" aria-hidden="true"></span><div class="dg__grupo" style="--h:185"><p class="dg__grupo-h">PIC — Controlador Programable de Interrupciones</p><span class="dg__via">pedidos</span><div class="dg__n" data-rol="clave" data-eco="IRR" style="--i:0;--n:5;--h:205"><div class="dg__cab"><span class="dg__r">IRR</span><span class="dg__c">22H · pedidos</span></div><div class="dg__d"><p><strong>Pedidos de interrupción</strong> de los periféricos. Indica con el <strong>bit en 1</strong>.</p></div></div><span class="dg__via">filtra</span><div class="dg__n" data-rol="clave" data-eco="IMR" style="--i:1;--n:5;--h:185"><div class="dg__cab"><span class="dg__r">IMR</span><span class="dg__c">21H · máscara</span></div><div class="dg__d"><p><strong>Máscara</strong>: habilita o deshabilita pedidos. <strong>Enmascara con 1.</strong></p></div></div><span class="dg__via">la que se atiende</span><div class="dg__n" data-rol="clave" data-eco="ISR" style="--i:2;--n:5;--h:265"><div class="dg__cab"><span class="dg__r">ISR</span><span class="dg__c">23H · en servicio</span></div><div class="dg__d"><p><strong>Interrupción en servicio.</strong> Indica con el <strong>bit en 1</strong>.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:3;--n:5;--h:290"><div class="dg__cab"><span class="dg__r">INT0 … INT7</span><span class="dg__c">24H … 2BH</span></div><div class="dg__d"><p>El <strong>vector (ID)</strong> de cada interrupción.</p></div></div><div class="dg__n" data-rol="neutro" data-eco="EOI" style="--i:4;--n:5;--h:320"><div class="dg__cab"><span class="dg__r">EOI</span><span class="dg__c">20H · fin de interrupción</span></div><div class="dg__d"><p>La CPU <strong>escribe 20H</strong> al terminar el servicio.</p></div></div></div><span class="dg__via">IntR — interrupt request</span><div class="dg__n" data-rol="neutro" style="--i:2;--n:4;--h:265"><div class="dg__cab"><span class="dg__r">Procesador</span></div><div class="dg__d"><p>Cuando la CPU está lista responde con <strong>IntA</strong> (<em>interrupt acknowledge</em>). El PIC le manda el <strong>n.º de interrupción por el bus de datos</strong>.</p></div></div><span class="dg__via">busca el vector en n.º × 4</span><div class="dg__n" data-rol="clave" data-eco="Memoria" style="--i:3;--n:4;--h:290"><div class="dg__cab"><span class="dg__r">Memoria</span><span class="dg__c">área de vectores de interrupción</span></div><div class="dg__d"><p>El área de vectores está en las <strong>posiciones más bajas</strong>. Cada entrada ocupa <strong>4 bytes</strong>: por eso la dirección del vector es el <strong>n.º de interrupción × 4</strong>.</p></div></div></div></div><div class="dg__nota"><p>Se resuelve <strong>por hardware</strong>: mucho más rápido que la encuesta por software (<em>polling</em>).</p></div><p class="fuentes">Fuente: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 33–36, 43–45 y <code>Prácticas/Practica 3 - Interrupciones por Hardware - Resolución - AC25.pdf</code>, p. 1–2.</p><details class="of__caja"><summary><strong>Como lo dio la cátedra</strong> <span>la fil. 35: la estructura interna completa</span></summary><div class="of__marco"><svg class="of of--ancha" viewBox="0 0 720 390" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Estructura interna del PIC: del lado del bus del sistema el buffer del bus de datos, la lógica de lectura y escritura y el buffer de cascada; del otro lado del bus interno la lógica de control con INT e INTA, y los tres registros ISR, IRR e IMR con la lógica de gestión de prioridad"> <defs><marker id="of-pta-pic" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="of-pta2" d="M 0 0 L 10 5 L 0 10 z" /></marker></defs> <text class="of-t of-b of-rot" x="14" y="362" text-anchor="start">BUS del SISTEMA</text> <rect class="of-caja of-h-mp" x="118" y="44" width="118" height="46" rx="4" /> <text class="of-t of-b of-chico" x="177" y="64" text-anchor="middle">BUFFER DEL</text> <text class="of-t of-b of-chico" x="177" y="80" text-anchor="middle">BUS DE DATOS</text> <rect class="of-caja of-h-mp" x="118" y="146" width="118" height="58" rx="4" /> <text class="of-t of-b of-chico" x="177" y="168" text-anchor="middle">LÓGICA DE</text> <text class="of-t of-b of-chico" x="177" y="183" text-anchor="middle">LECTURA Y</text> <text class="of-t of-b of-chico" x="177" y="198" text-anchor="middle">ESCRITURA</text> <rect class="of-caja of-h-mp" x="118" y="252" width="118" height="58" rx="4" /> <text class="of-t of-b of-chico" x="177" y="274" text-anchor="middle">BUFFER DE</text> <text class="of-t of-b of-chico" x="177" y="289" text-anchor="middle">CASCADA Y</text> <text class="of-t of-b of-chico" x="177" y="304" text-anchor="middle">COMPARADOR</text> <text class="of-t of-num" x="110" y="72" text-anchor="end">D0..D7</text> <text class="of-t of-num" x="110" y="160" text-anchor="end">−RD</text> <text class="of-t of-num" x="110" y="175" text-anchor="end">−WR</text> <text class="of-t of-num" x="110" y="190" text-anchor="end">A0</text> <text class="of-t of-num" x="110" y="205" text-anchor="end">−CS</text> <text class="of-t of-num" x="110" y="266" text-anchor="end">CAS 0</text> <text class="of-t of-num" x="110" y="281" text-anchor="end">CAS 1</text> <text class="of-t of-num" x="110" y="296" text-anchor="end">CAS 2</text> <text class="of-t of-num" x="110" y="311" text-anchor="end">−SP/−EN</text> <path class="of-busint" d="M 256 34 L 256 340" /> <path class="of-busint" d="M 264 34 L 264 340" /> <text class="of-t of-num" x="260" y="360" text-anchor="middle">bus interno</text> <rect class="of-caja of-h-log" x="292" y="44" width="400" height="46" rx="4" /> <text class="of-t of-b of-chico" x="492" y="64" text-anchor="middle">LÓGICA</text> <text class="of-t of-b of-chico" x="492" y="80" text-anchor="middle">DE CONTROL</text> <text class="of-t of-num" x="392" y="26" text-anchor="middle">INTA</text> <text class="of-t of-num" x="600" y="26" text-anchor="middle">INT</text> <path class="of-fl2" d="M 392 34 L 392 42" marker-end="url(#of-pta-pic)" /> <path class="of-fl2" d="M 600 42 L 600 34" marker-end="url(#of-pta-pic)" /> <rect class="of-caja of-h-cac of-resalta" x="292" y="136" width="112" height="150" rx="4" /> <text class="of-t of-b" x="348" y="196" text-anchor="middle">I.S.R.</text> <text class="of-t of-b of-chico" x="348" y="222" text-anchor="middle">(In Service</text> <text class="of-t of-b of-chico" x="348" y="237" text-anchor="middle">Register)</text> <rect class="of-caja of-h-pri" x="420" y="136" width="110" height="150" rx="4" /> <text class="of-t of-b of-chico" x="475" y="190" text-anchor="middle">LÓGICA DE</text> <text class="of-t of-b of-chico" x="475" y="205" text-anchor="middle">GESTIÓN DE</text> <text class="of-t of-b of-chico" x="475" y="220" text-anchor="middle">PRIORIDAD</text> <rect class="of-caja of-h-cac of-resalta" x="546" y="136" width="112" height="150" rx="4" /> <text class="of-t of-b" x="602" y="196" text-anchor="middle">I.R.R.</text> <text class="of-t of-b of-chico" x="602" y="222" text-anchor="middle">(Interrupt</text> <text class="of-t of-b of-chico" x="602" y="237" text-anchor="middle">Request Reg.)</text> <rect class="of-caja of-h-cac of-resalta" x="292" y="300" width="366" height="40" rx="4" /> <text class="of-t of-b" x="475" y="318" text-anchor="middle">IMR</text> <text class="of-t of-b of-chico" x="475" y="334" text-anchor="middle">(Interrupt Mask Register)</text> <text class="of-t of-num" x="700" y="152" text-anchor="start">IR0</text> <path class="of-fl2" d="M 694 148 L 662 148" marker-end="url(#of-pta-pic)" /> <text class="of-t of-num" x="700" y="169" text-anchor="start">IR1</text> <path class="of-fl2" d="M 694 165 L 662 165" marker-end="url(#of-pta-pic)" /> <text class="of-t of-num" x="700" y="186" text-anchor="start">IR2</text> <path class="of-fl2" d="M 694 182 L 662 182" marker-end="url(#of-pta-pic)" /> <text class="of-t of-num" x="700" y="203" text-anchor="start">IR3</text> <path class="of-fl2" d="M 694 199 L 662 199" marker-end="url(#of-pta-pic)" /> <text class="of-t of-num" x="700" y="220" text-anchor="start">IR4</text> <path class="of-fl2" d="M 694 216 L 662 216" marker-end="url(#of-pta-pic)" /> <text class="of-t of-num" x="700" y="237" text-anchor="start">IR5</text> <path class="of-fl2" d="M 694 233 L 662 233" marker-end="url(#of-pta-pic)" /> <text class="of-t of-num" x="700" y="254" text-anchor="start">IR6</text> <path class="of-fl2" d="M 694 250 L 662 250" marker-end="url(#of-pta-pic)" /> <text class="of-t of-num" x="700" y="271" text-anchor="start">IR7</text> <path class="of-fl2" d="M 694 267 L 662 267" marker-end="url(#of-pta-pic)" /> </svg></div><div class="of__nota"><p>El esquema completo tiene <strong>dos lados separados por el bus interno</strong>. Del lado del <strong>bus del sistema</strong>: el buffer del bus de datos (<code>D0..D7</code>), la lógica de lectura y escritura (<code>−RD</code>, <code>−WR</code>, <code>A0</code>, <code>−CS</code>) y el buffer de cascada y comparador (<code>CAS 0..2</code>, <code>−SP/−EN</code>). Del otro lado: la <strong>lógica de control</strong>, que es la que maneja <code>INT</code> e <code>INTA</code>, y abajo los tres registros con la <strong>lógica de gestión de prioridad</strong> en el medio.</p><p><strong>Los tres marcados en rojo son los que señaló la cátedra</strong>: <code>ISR</code>, <code>IRR</code> e <code>IMR</code>, que son los que hay que saber. Lo que agrega esta figura sobre el diagrama de arriba es <strong>dónde están</strong>: <code>IRR</code> es el que recibe las ocho líneas <code>IR0..IR7</code>, e <code>IMR</code> está debajo de los tres, atravesado, porque filtra lo que pasa.</p></div><p class="fuentes">Redibujado de: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 35. No es la imagen de la filmina.</p></details></figure>
<!-- diagrama:fin pic -->

<p class="fuentes">Fuente: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 22–23, 26–27 (ciclo) y fil. 33–36, 43–45 (PIC), más <code>Prácticas/Practica 3 - Interrupciones por Hardware - Resolución - AC25.pdf</code>, p. 1–2 (funciones y direcciones de los registros).</p>

## Ventajas y desventajas o comparaciones

### Las 3 opciones para identificar el origen del pedido

| | Opción 1 — línea por interrupción | Opción 2 — polling | Opción 3 — vectorizada (PIC) |
|---|---|---|---|
| **Líneas en la CPU** | Una por dispositivo | Una sola | Una sola |
| **Identificación** | Implícita en la línea | Por software | Por hardware |
| **Ventaja** | Implementación bastante sencilla | No consume líneas de CPU | Mucho más rápido; el PIC además genera el vector, administra prioridades y habilita interrupciones |
| **Desventaja** | Costoso; restringido a un número reducido de líneas (por ejemplo 3 o 4) | Relativamente lento e ineficiente: hay que consultar uno por uno | Requiere hardware adicional (el PIC) |

### Interrupciones por hardware externas vs. internas (trap)

| | Externas (*interrupt request*) | Internas (*trap* / excepción) |
|---|---|---|
| **Origen** | Dispositivos conectados al subsistema de E/S | Situaciones propias del proceso en ejecución |
| **Vínculo con E/S** | Sí | No |
| **Momento de ocurrencia** | **Aleatorias**, asincrónicas: en cualquier instante de tiempo | **No estrictamente aleatorias** |
| **Relación con el proceso en ejecución** | Pueden o no estar relacionadas | Propias del proceso |

### Enmascarables vs. no enmascarables

| | Enmascarables | No enmascarables |
|---|---|---|
| **¿Se pueden ignorar?** | Sí, el procesador puede inhibir su atención | No, se atienden indefectiblemente |
| **Asociadas a** | Operaciones menos críticas, por ejemplo de E/S | Eventos críticos, peligrosos o de alta prioridad |
| **En el 8086** | INTR (con flag IF asociado) | NMI |

### Interrupción vs. llamado a subrutina

El retorno del servicio retoma la tarea suspendida en el punto donde se detuvo,
**de una manera similar al llamado a subrutina**. La diferencia la marca la
instrucción de retorno: IRET es similar a RET por utilizar la pila, pero
**recupera además una copia del registro de estado** junto con la dirección de
retorno. En el MSX88, IRET extrae **6 bytes** de la pila: 4 para la dirección de
retorno y 2 para el registro de estado.

<p class="fuentes">Fuente: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 3, 15, 17, 19, 28–34, 37 y <code>Teorías/2 anexo clase 02 ejer_int_en _MSX88.pdf</code>, fil. 14.</p>

## Ejemplo del curso

### Interrupciones del i8086

- **2 interrupciones por hardware:** **INTR** (enmascarable, con flag **IF**
  asociado que determina si va a ser atendida o no) y **NMI** (no enmascarable).
- El procesador dispone de una señal de reconocimiento de interrupción **INTA**.
- **1 instrucción de interrupción por software:** `INT n`, con n entre 0 y 255.
- Instrucción de retorno de interrupción: **IRET**.
- **2 banderas** relacionadas con las interrupciones:
    - **IF** — habilita/deshabilita la INTR (si IF = 0 no se atiende la INTR).
    - **TF** — habilita/deshabilita el modo *trace* (*single-step*), mecanismo
      implementado mediante una interrupción —la interrupción de trace— que
      habilita a la CPU a ejecutar de a 1 instrucción por vez.
- El esquema de manejo es **vectorizado**. El área de memoria donde están los
  vectores está en las **posiciones más bajas de memoria** (normalmente tipo
  RAM): **0000–03FF** (= 1024 bytes).
- En total hay **256 vectores**, identificados como 0 a 255 (00–FFH),
  correspondientes a 256 interrupciones distintas. Cada vector ocupa **4 bytes**:
  2 para el registro de segmento de código (CS) y 2 para el Contador de Programa
  (IP).

### Interrupciones del MSX88

El procesador usado en el simulador MSX88 es una **versión simplificada del
8086**, por lo que presenta algunas diferencias respecto de la CPU verdadera.

- **Por hardware:** línea **INT** (enmascarable) con su línea de reconocimiento
  **INTA**, y línea **NMI** (no enmascarable).
- **Por software:** instrucción `INT xx`, retorno de interrupción `IRET`.
- Los vectores están en la parte más baja de la memoria. Cada entrada es una
  **palabra doble (4 bytes)** que contiene la dirección del procedimiento que
  brinda el servicio; **la parte alta del vector es 0** (ej. `0000yyyy`, donde
  `yyyy` es la dirección lógica/física).

**Vectores preasignados del MSX88:**

| Tipo | Servicio |
|---|---|
| 0 | Finaliza ejecución de programa |
| 3 | Punto de parada para depuración/seguimiento |
| 6 | Lectura de entrada estándar. Requiere el uso de BX |
| 7 | Escritura de salida estándar. Requiere BX y AL |

**Interrupciones de hardware preasignadas del MSX88:**

| Línea | Fuente |
|---|---|
| INT0 | Tecla **F10** — produce una interrupción cada vez que se presiona F10 |
| INT1 | **Timer** — conectada a la salida del Timer |
| INT2 | **Handshake** — conectada a una salida para handshake |
| INT3 | **DMA** — conectada a la salida del puerto a impresora |
| INT4 a INT7 | No usadas |

**Registros del PIC en el MSX88.** Se sitúan a partir de la dirección **20H** del
espacio de direcciones de E/S y se acceden con operaciones de lectura y escritura
en el espacio de E/S, es decir con las instrucciones `IN` y `OUT`:

| Dirección | Registro |
|---|---|
| 20H | EOI |
| 21H | IMR |
| 22H | IRR |
| 23H | ISR |
| 24H | INT0 |
| … | … |
| 2BH | INT7 |

!!! tip "Conceptos del ejercicio de la tecla F10"
    Aunque **el final no toma assembly**, el ejercicio del anexo explica
    conceptos que sí se preguntan:

    - **Instalar el vector.** `ORG 40` ubica la interrupción en el lugar 10 de la
      tabla de vectores: como cada entrada ocupa 4 bytes, la dirección es
      4 × 10 = 40. Ahí va la dirección de la primera instrucción del servicio.
    - **Enmascarar.** Cargar **FEh en el IMR** pone el bit 0 en 0 y los restantes
      bits en 1, enmascarando todas las interrupciones **menos la INT0**, que
      corresponde a la tecla F10. Recordar que el IMR **enmascara con 1**.
    - **Cargar el vector en el PIC.** Se escribe en el registro **INT0** del PIC
      —dirección 24H, es decir PIC+4— el valor de la posición en la tabla de
      vectores; en ese registro se buscará dicha posición para la interrupción
      producida por F10.
    - **STI y CLI** activan y desactivan interrupciones. Cuando se activa la
      bandera I, permite que por el terminal INT del procesador "ingresen"
      interrupciones; cuando se desactiva el bit, se ignoran los cambios en el
      terminal INT.
    - **EOI.** La CPU debe indicarle al controlador PIC la **culminación del
      servicio** de cada interrupción de hardware. Por lo tanto, al final de la
      rutina de servicio se escribe en el registro de comandos **EOI** un comando
      (número) que indique ese final de atención. La dirección del registro
      coincide con el valor a escribir (`OUT 20H, 20H`).

    El **Timer** del MSX88 posee dos registros de 8 bits: **COMP** —registro de
    comparación que determina el módulo de la cuenta— y **CONT** —registro
    contador, que muestra la cuenta de los pulsos de la señal aplicada a la
    entrada del periférico—. Cuando el valor de CONT coincide con el de COMP
    provoca una señal de salida. Direcciones de registros 10H y 11H, frecuencia
    1 Hz.

<p class="fuentes">Fuente: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 37–45 y <code>Teorías/2 anexo clase 02 ejer_int_en _MSX88.pdf</code>, fil. 7–15.</p>

### La Práctica 3 — interrupciones por hardware con el PIC

La **Práctica 3 resuelta** trabaja los mismos conceptos sobre el simulador
**VonSim**. Sus objetivos: *comprender la utilidad de las interrupciones por
hardware y el funcionamiento del PIC; utilizar el TIMER, F10 y el dispositivo de
handshaking mediante interrupciones*.

#### Función de cada registro del PIC, con ejemplos

| Dir. | Registro | Función | Ejemplo y qué significa |
|---|---|---|---|
| `20h` | **EOI** | **Fin de Interrupción. Sólo para escribir:** se debe mandar el comando de fin de interrupción **cuando se terminó de servir la interrupción** (valor `20h`) | No aplica |
| `21h` | **IMR** | **Registro de Máscara de Interrupciones.** Permite **enmascarar selectivamente** las interrupciones que va a recibir el PIC. **Cada bit representa una línea** | `1111 1101` → **está habilitada la INT1 (bit 1 en 0)**, conectada al Timer |
| `23h` | **ISR** | **Registro de Interrupción en Servicio.** El bit que representa **la línea que se está atendiendo estará en 1** (bit 0 ↔ INT0 … bit 7 ↔ INT7), el resto en 0. **Si no hay interrupciones atendiéndose, todos los bits valen 0** | `0000 0100` → **la CPU está ejecutando el manejador de INT2**, conectada al HandShake |
| `24h` | **INT0** | **ID de Línea INT0.** Almacena el **ID de la interrupción asociada al dispositivo F10** para **buscar en el vector de interrupciones la dirección de comienzo de la subrutina que lo atiende** | `15` → **es el número de vector que se le enviará a la CPU**. **Multiplicado por 4 (15 × 4 = 60)** da la dirección de memoria donde debe estar la dirección de la rutina |
| `25h` | **INT1** | Ídem, para el **Timer** | `10` → 10 × 4 = **40** |
| `26h` | **INT2** | Ídem, para el **Handshake** | `25` → 25 × 4 = **100** |

!!! important "La regla del ×4"
    **El ID que se carga en el registro INTn del PIC no es una dirección: es el
    número de vector.** La dirección donde está la rutina se obtiene
    **multiplicando por 4**, porque **cada entrada de la tabla de vectores ocupa 4
    bytes**. Es el mismo cálculo del `ORG 40` del anexo (4 × 10).

#### Cómo se enmascara: la tabla de configuración

La práctica hace configurar el IMR para distintas combinaciones de dispositivos.
**Recordar que el IMR enmascara con 1** (0 = habilitada):

| Dispositivos habilitados | IMR |
|---|---|
| **F10** (INT0) | `1111 1110` |
| **Timer** (INT1) | `1111 1101` |
| **Handshake** (INT2) | `1111 1011` |
| **Sin interrupciones** | `1111 1111` |
| **F10 y Timer** | `1111 1100` |
| **Timer y Handshake** | `1111 1001` |
| **F10, Timer y Handshake** | `1111 1000` |

#### Las preguntas conceptuales del contador de pulsaciones

**¿Qué hacen CLI y STI, y qué pasaría sin ellas?**

> *CLI inhibe las interrupciones enmascarables; STI las vuelve a habilitar. Las
> interrupciones enmascarables son las gestionadas por el PIC.*
>
> **Si no están mientras configuramos el PIC, la CPU podría recibir un pedido de
> interrupción de un vector que aún no está configurado** —en ese caso el registro
> INT0—; **eso podría hacer que la CPU busque la rutina manejadora en la dirección
> equivocada y se termine ejecutando código en otra dirección de memoria.**

**¿Por qué el valor `0FEH`?** Para **configurar el IMR y habilitar solamente la
interrupción de F10**.

**¿Qué le indica al PIC que la interrupción terminó?** **Escribir el valor `20h` en
el registro EOI.**

<p class="fuentes">Fuente: <code>Prácticas/Practica 3 - Interrupciones por Hardware - Resolución - AC25.pdf</code>, p. 1–4.</p>

## Repaso de este tema

Terminaste de leer. Ahora **producí**, que es lo que se evalúa:

<ul class="pract-repaso">
  <li><a href="../../practica/conceptos/?tema=interrupciones">Armá la respuesta de Interrupciones</a></li>
  <li><a href="../../practica/conceptos/?tema=interrupciones">Ordená sus secuencias</a></li>
  <li><a href="../../practica/quiz/?tema=interrupciones">Quiz conceptual</a></li>
  <li><a href="../../practica/juego/?tema=interrupciones">Contrarreloj sólo de este tema</a></li>
  <li><a href="../../practica/fichas/?tema=interrupciones">Fichas de recuperación activa</a></li>
</ul>

## Preguntas de final sobre este tema

[:material-help-box: Ver el banco de preguntas de interrupciones](../finales/temas/interrupciones.md)

## Fuentes citadas

- `Teorías/02 Arq clase2 Interrupciones.pdf` — 46 filminas. Fuente primaria del
  tema.
- `Teorías/2 anexo clase 02 ejer_int_en _MSX88.pdf` — 15 filminas. Ejercicios de
  práctica y detalles del simulador MSX88.
- `Prácticas/Practica 3 - Interrupciones por Hardware - Resolución - AC25.pdf` —
  p. 1–4. Función de cada registro del PIC con ejemplos, tabla de configuración
  del IMR y las preguntas conceptuales sobre CLI/STI y EOI.

**Referencias que da la propia cátedra** (fil. 46): William Stallings, capítulo 3;
MSX88, Manual de usuario. Lectura recomendada: *"Interrupciones en la arquitectura
INTEL IA32"*, Blázquez, J.M., 2004.

<!-- stallings:inicio interrupciones -->
<details class="st__det"><summary><strong>Dónde leer esto en Stallings</strong> <span>(2 capítulos)</span></summary><section class="st" data-tema="interrupciones"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 3</span><span class="st__ct">Perspectiva de alto nivel del funcionamiento y de las interconexiones</span><span class="st__cp">pp. 57–102</span></p><ul class="st__secs"><li><span class="st__num">3.2</span><span class="st__t">Funcionamiento del computador</span><span class="st__p">p.&nbsp;61</span></li></ul><p class="st__nota">Acá está el <strong>ciclo de instrucción con la fase de interrupción</strong>, el tratamiento de interrupciones múltiples (secuencial y anidado) y qué se salva en la pila. Es la contraparte de la clase 2.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 7</span><span class="st__ct">Entrada/salida</span><span class="st__cp">pp. 207–252</span></p><ul class="st__secs"><li><span class="st__num">7.4</span><span class="st__t">E/S mediante interrupciones</span><span class="st__p">p.&nbsp;221</span></li></ul><p class="st__nota">El <strong>tratamiento de la interrupción desde el lado del hardware</strong>: líneas múltiples, consulta software (polling), encadenamiento (daisy chain) y arbitraje por bus.</p></div></section></details>
<!-- stallings:fin interrupciones -->
