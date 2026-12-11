# DMA — Acceso Directo a Memoria

<!-- audio:inicio dma -->
<div class="audio" data-slug="dma"><p class="audio__cab"><strong>Escuchar esta ficha</strong><span class="audio__dur">11:01</span></p><audio class="audio__el" controls preload="none" src="/final-arquitectura-de-computadoras/audio/dma.mp3"></audio><script type="application/json" class="audio__datos">{"slug": "dma", "capitulos": [{"t": 0.0, "titulo": "de eme a, Acceso Directo a Memoria"}, {"t": 2.97, "titulo": "Definición"}, {"t": 37.21, "titulo": "Desarrollo"}, {"t": 403.86, "titulo": "Diagrama"}, {"t": 510.85, "titulo": "Ventajas y desventajas o comparaciones"}, {"t": 582.5, "titulo": "Ejemplo del curso"}, {"t": 624.89, "titulo": "Repaso de este tema"}, {"t": 630.46, "titulo": "Preguntas de final sobre este tema"}, {"t": 636.3, "titulo": "Fuentes citadas"}], "anexo": [{"id": "ac-formula-1", "tipo": "formula", "texto": "bus master = DMAC + periférico, bus slave = memoria."}, {"id": "ac-tabla-1", "tipo": "tabla", "cols": ["Por ráfagas (burst)", "Por robo de ciclo (cycle-stealing)"]}, {"id": "ac-tabla-2", "tipo": "tabla", "cols": ["Programada con espera", "Por interrupción", "DMA"]}, {"id": "ac-tabla-3", "tipo": "tabla", "cols": ["Selector", "Multiplexor"]}]}</script><details class="audio__anexo"><summary><strong>Anexo</strong> <span>lo que el audio no puede leer (4 cosas)</span></summary><ol class="audio__lista"><li><a class="audio__nx" href="#ac-formula-1">Fórmula 1</a><span class="audio__que"><code>bus master = DMAC + periférico, bus slave = memoria.</code></span><span class="audio__donde">2. Fase de ejecución de la transferencia</span></li><li><a class="audio__nx" href="#ac-tabla-1">Tabla 1</a><span class="audio__que">Por ráfagas (burst) · Por robo de ciclo (cycle-stealing)</span><span class="audio__donde">Ráfaga vs. robo de ciclo</span></li><li><a class="audio__nx" href="#ac-tabla-2">Tabla 2</a><span class="audio__que">Programada con espera · Por interrupción · DMA</span><span class="audio__donde">DMA frente a las otras 2 técnicas de gestión de E/S</span></li><li><a class="audio__nx" href="#ac-tabla-3">Tabla 3</a><span class="audio__que">Selector · Multiplexor</span><span class="audio__donde">Canal selector vs. canal multiplexor</span></li></ol></details></div>
<!-- audio:fin dma -->

## Definición

**El Acceso Directo a Memoria (DMA) es una técnica de transferencia de datos
entre periférico y memoria sin intervención directa de la CPU.**

Comúnmente es llevada a cabo por un **"Controlador de DMA" (DMAC)** específico,
encargado de llevar a cabo la transferencia. Físicamente está ubicado sobre el
bus del sistema, entre el módulo de E/S y la memoria.

Es la **tercera** de las 3 estrategias básicas de gestión de la transferencia de
E/S, junto con la E/S programada con espera de respuesta y la E/S programada
administrada por interrupción —las otras dos sí requieren intervención directa de
la CPU en cada dato—.
[Ver Entrada/Salida](entrada-salida.md).

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 24, 44.</p>

## Desarrollo

### El DMAC como maestro del bus

Dado que la transferencia por DMA **requiere el uso del bus**, tanto el DMAC como
la CPU pueden tomarlo: **el DMAC y la CPU "compiten" por el uso del bus**.

Cuando el DMAC toma el bus **actúa como *master*** durante la transferencia, y
debe ser capaz de:

- **Solicitar el uso del bus** mediante las señales y la lógica de arbitraje
  necesarias.
- **Especificar la dirección de memoria** sobre la que se realiza la
  transferencia.
- **Generar las señales de control** del bus.
- **Especificar el tipo de operación** (lectura/escritura).
- **Generar las señales de sincronización** de la transferencia.

Cuando la CPU entrega el bus al DMAC —el chip 8237 en el esquema de la teoría—,
**se desconecta lógicamente del mismo**, y es el DMAC el que toma el control del
bus.

### Las 3 fases de una transferencia por DMA

El proceso de transferencia requiere realizar una serie de acciones o fases
relativamente complejas. Las principales son:

#### 1. Fase de inicialización

La CPU debe **configurar el módulo de E/S y el DMAC** con los parámetros de la
transferencia.

=== "Inicialización de la interfaz de E/S"

    - **Tipo de transferencia** (lectura/escritura).
    - **Configuración del periférico**.
    - Otra información de control para el periférico —por ejemplo, si es un
      disco se especifica el número de pista, sector, etc.—.

=== "Inicialización del DMAC"

    - **N.º de bytes o palabras** a transferir.
    - **Tipo de transferencia** (lectura/escritura).
    - **Dirección de memoria inicial** para la transferencia.
    - Otra información de la transferencia.

#### 2. Fase de ejecución de la transferencia

1. Cuando el **periférico está listo**, pide al DMAC iniciar la transferencia
   mediante una **señal física**.
2. Cuando el DMAC recibe el pedido del periférico, **pide el control del bus**
   mediante alguna señal especial a la CPU. La CPU típicamente dispone de algunas
   señales destinadas a implementar las transferencias por DMA.
3. Cuando reconoce el pedido de DMA, la CPU **entrega (libera) el bus** y se
   "desconecta" lógicamente del mismo: ya no lo controla.
4. La CPU **avisa al DMAC que liberó el bus** mediante otra señal especial.
5. Al liberar la CPU el bus, el **DMAC toma el control** y ejecuta la
   transferencia hasta terminarla.
6. El DMAC **avisa al periférico** que puede iniciar la transferencia.
7. El periférico comienza a **transferir los datos a través del bus con la
   memoria, de a uno por vez**. La transferencia implica que:
   **bus master = DMAC + periférico**, **bus slave = memoria**.
8. Después de la transferencia de **cada palabra** se actualizan los registros
   del DMAC:
    - N.º de bytes faltantes (o cuenta de los que se transfirieron).
    - Próxima dirección de memoria donde guardar el dato (anterior o posterior a
      la corriente).
9. Cuando el **número de bytes faltantes es igual a 0**, significa que transfirió
   todos los datos y **terminó la transferencia**.

#### 3. Fase de finalización y análisis de la transferencia

1. Una vez que termina la fase 2, el DMAC **libera el bus** y le avisa a la CPU
   por medio de una señal física.
2. La CPU **retoma el control del bus**.
3. El DMAC suele activar además una **señal de interrupción** para indicar a la
   CPU la finalización de la operación de E/S solicitada.
4. La CPU, mediante la interrupción, **verifica el resultado de la
   transferencia** vía los registros internos del DMAC. Algunos resultados a
   verificar:
    - ¿Transferencia OK o fallida?
    - ¿Errores? ¿Tipo de errores?
    - Estado del periférico.

<!-- practica:inicio INL-DMA-01 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-DMA-01"></div>
<script type="application/json" id="in-INL-DMA-01">{"items":[{"id":"INL-DMA-01","tema":"dma","tema_nombre":"DMA — Acceso Directo a Memoria","consigna":"Durante la fase de ejecución, ¿quién es el bus master y quién el slave?","opciones":[{"texto":"Master: la CPU. Slave: el DMAC.","explicacion":"La CPU justamente entregó el bus y se desconectó lógicamente."},{"texto":"Master: DMAC + periférico. Slave: la memoria.","explicacion":"Correcto. Por eso la transferencia es directa entre periférico y memoria."},{"texto":"Master: la memoria. Slave: el periférico.","explicacion":"La memoria es el extremo pasivo de la transferencia."},{"texto":"No hay master: el bus queda libre.","explicacion":"Siempre hay un master; si no, nadie podría iniciar la transferencia."}],"correctas":[1],"fuente":"Teorías/03 Arq clase3 EntradaSalida.pdf, fil. 33–43."}],"temas":[]}</script>
<!-- practica:fin INL-DMA-01 -->

### Técnicas de transferencia por DMA

Hay varias formas distintas de implementar las transferencias por DMA. La teoría
desarrolla **2**:

#### Por ráfagas (*burst*)

Es la vista hasta ahora. El DMAC solicita el control del bus a la CPU. **Cuando
la CPU concede el bus, el DMAC no lo libera hasta haber finalizado la
transferencia de todo el bloque de datos completo.**

- **Ventaja:** la transferencia se realiza de **forma muy rápida**, limitada por
  la velocidad del periférico.
- **Desventaja:** durante el tiempo que dura la transferencia **la CPU no puede
  utilizar el bus con memoria**, lo que puede **degradar el rendimiento del
  sistema**.

#### Por robo de ciclo (*cycle-stealing*)

El DMAC solicita el control del bus a la CPU. **Cuando la CPU concede el bus, se
realiza la transferencia de una única palabra y después el DMAC libera el bus.**
El DMAC solicita el control del bus **tantas veces como sea necesario** hasta
finalizar la transferencia del bloque completo: **el uso del bus se reparte entre
la CPU y el DMAC**.

- **Ventaja:** **no se degrada tanto** el rendimiento del sistema y de la CPU.
- **Desventaja:** la transferencia **puede tardar un poco más** de tiempo.

!!! important "El robo de ciclo NO es una interrupción"
    La toma y liberación del bus por parte de la CPU **no es una interrupción**:
    el procesador **no debe guardar el contexto**, no está interrumpiendo su
    tarea.

    Si bien el trabajo de la CPU es más lento que si no estuviera presente la
    transferencia por DMA, **no será tanto como si tuviera que estar desconectada
    del bus todo el tiempo**. En general, para transferencias de E/S de
    **múltiples palabras, la técnica por robo de ciclo es la más eficiente**, ya
    que permite implementar la transferencia por DMA **al mismo tiempo que la CPU
    continúa trabajando** en su tarea.

<!-- practica:inicio INL-DMA-02 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-DMA-02"></div>
<script type="application/json" id="in-INL-DMA-02">{"items":[{"id":"INL-DMA-02","tema":"dma","tema_nombre":"DMA — Acceso Directo a Memoria","consigna":"Sobre el robo de ciclo, ¿qué es cierto?","opciones":[{"texto":"Transfiere una palabra y libera el bus, pidiéndolo tantas veces como haga falta.","explicacion":"Correcto. El uso del bus se reparte entre la CPU y el DMAC."},{"texto":"Es una interrupción, así que la CPU guarda su contexto.","explicacion":"NO es una interrupción: el procesador no guarda contexto. Es el punto que más se confunde."},{"texto":"Es siempre más rápido que la ráfaga.","explicacion":"Es más lento: la ráfaga no suelta el bus hasta terminar. Lo que gana es no degradar tanto el rendimiento."},{"texto":"Para transferencias de múltiples palabras suele ser la técnica más eficiente.","explicacion":"Correcto, porque permite que la CPU siga trabajando mientras se transfiere."}],"correctas":[0,3],"fuente":"Teorías/03 Arq clase3 EntradaSalida.pdf, fil. 45–48."}],"temas":[]}</script>
<!-- practica:fin INL-DMA-02 -->

### Canales de E/S — la extensión del concepto de DMA

En el **nivel más alto** de la escala de transferencias de E/S están los
**canales de E/S**, que representan una **extensión al concepto de DMA**.

Los canales de E/S tienen la habilidad de **ejecutar programas de servicios de
E/S**, lo que les permite tener un **completo control de la transferencia de
datos**:

- **La CPU no ejecuta las instrucciones de E/S**: las realiza el procesador
  incluido en el canal.
- El programa que ejecuta el procesador interno del canal está **almacenado en la
  memoria principal**.
- La CPU solamente interviene para **iniciar la transferencia** y dar la orden de
  ejecutar el programa de E/S que está en memoria.
- El programa de servicio de E/S especifica **dispositivos, áreas de memoria a
  usar, prioridades y acciones ante errores**.

**Hay 2 tipos básicos de canales de E/S:**

=== "Canal selector"

    - Controla varios dispositivos de alta velocidad, **de a uno por vez**.
    - El canal **selecciona un dispositivo** y efectúa la transferencia sobre el
      dispositivo seleccionado.
    - Cada dispositivo tiene asociado un **controlador o módulo de E/S** que lo
      maneja.
    - Por lo tanto, **el canal de E/S ocupa el lugar de la CPU** en el control
      del módulo de E/S.
    - **Sólo puede atender 1 dispositivo a la vez.**

=== "Canal multiplexor"

    - Controla varios dispositivos de alta velocidad, **incluso
      simultáneamente**.
    - El canal **multiplexa la atención** entre los dispositivos seleccionados.
    - El multiplexado puede ser:
        - **Multiplexor de bytes:** acepta y transmite de a caracteres.
        - **Multiplexor de bloques:** intercala bloques de datos desde distintos
          dispositivos.
    - **Puede atender varios dispositivos a la vez.**

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 45–52, 55–58, 59–64.</p>

## Diagrama

### El DMA frente a las otras 2 técnicas de gestión de E/S

El DMA es la tercera de las tres técnicas, y se entiende por contraste con las
otras dos: mirá qué hace la CPU en cada una y dónde deja de intervenir.

<motor-leccion escena="es-tres-tecnicas" paso-a-paso></motor-leccion>

<!-- diagrama:inicio tecnicas-es -->
<figure class="dg" data-esquema="tecnicas-es" aria-label="Diagrama: Las 3 técnicas de gestión de la transferencia de E/S"><div class="dg__titulo"><p class="dg__mnemo">La CPU espera, la CPU se entera, o la CPU no interviene.</p></div><div class="dg__parte dg-columnas"><div class="dg__nodos" style="--cols:3"><div class="dg__col dg__n" data-rol="mal" style="--h:2;--i:0"><div class="dg__cab"><span class="dg__col-h">1 · E/S programada con espera de respuesta</span><span class="dg__col-c">la CPU espera ociosa</span></div><div class="dg__d"><p><strong>La CPU interviene en cada dato</strong> y espera ociosa entre uno y otro.</p></div><div class="dg__sub"><div class="dg__n" data-rol="neutro" style="--i:0;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">La CPU envía la orden de E/S al módulo</span></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">La CPU lee el registro de estado</span><span class="dg__c">del módulo de interfaz</span></div></div><div class="dg__n" data-rol="mal" style="--i:2;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">¿Está preparado?</span></div><div class="dg__d"><p><strong>NO → vuelve a leer el estado.</strong> La CPU permanece <strong>ociosa</strong>.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:3;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">SÍ → la CPU transfiere 1 dato</span></div></div><div class="dg__n" data-rol="neutro" style="--i:4;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">¿Quedan datos? SÍ → vuelve al paso 2</span></div></div></div></div><div class="dg__col dg__n" data-rol="aviso" style="--h:32;--i:1"><div class="dg__cab"><span class="dg__col-h">2 · E/S programada administrada por interrupción</span><span class="dg__col-c">la CPU se entera cuando hay dato</span></div><div class="dg__d"><p><strong>La CPU interviene en cada dato</strong>, pero no espera: entre dato y dato puede ejecutar otra tarea.</p></div><div class="dg__sub"><div class="dg__n" data-rol="neutro" style="--i:0;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">La CPU envía la orden READ al módulo</span></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">El módulo pide el dato al periférico</span></div></div><div class="dg__n" data-rol="aviso" style="--i:2;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">El periférico busca el dato</span></div><div class="dg__d"><p><strong>Mientras tanto la CPU sigue con otras tareas.</strong></p></div></div><div class="dg__n" data-rol="neutro" style="--i:3;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">El módulo emite un pedido de interrupción</span></div></div><div class="dg__n" data-rol="neutro" style="--i:4;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">La CPU bifurca al servicio y lee el dato</span></div></div><div class="dg__n" data-rol="neutro" style="--i:5;--n:6;--h:32"><div class="dg__cab"><span class="dg__r">La CPU retorna a la tarea interrumpida</span></div></div></div></div><div class="dg__col dg__n" data-rol="ok" style="--h:145;--i:2"><div class="dg__cab"><span class="dg__col-h">3 · E/S con acceso directo a memoria (DMA)</span><span class="dg__col-c">la CPU no interviene</span></div><div class="dg__d"><p><strong>La CPU NO interviene en la transferencia</strong>: sólo prepara y verifica el resultado.</p></div><div class="dg__sub"><div class="dg__n" data-rol="neutro" style="--i:0;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Fase 1 · Inicialización</span></div><div class="dg__d"><p>La CPU configura el módulo de E/S y el DMAC: <strong>tipo, n.º de bytes y dirección inicial</strong>.</p></div></div><div class="dg__n" data-rol="ok" style="--i:1;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Fase 2 · Ejecución</span></div><div class="dg__d"><p>El DMAC <strong>pide el bus</strong>; la CPU lo libera y se <strong>desconecta lógicamente</strong>; el DMAC actúa como <strong>bus master</strong> y transfiere de a una palabra.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:2;--n:3;--h:145"><div class="dg__cab"><span class="dg__r">Fase 3 · Finalización</span></div><div class="dg__d"><p>El DMAC libera el bus e <strong>interrumpe</strong> a la CPU. La CPU verifica el resultado en los <strong>registros internos del DMAC</strong>.</p></div></div></div></div></div></div><p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 24–28, 44–52.</p><details class="of__caja"><summary><strong>Como lo dio la cátedra</strong> <span>la fil. 44: dónde está físicamente el DMAC</span></summary><div class="of__marco"><svg class="of of--ancha" viewBox="0 0 740 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ubicación física del controlador de DMA: la CPU, la memoria, el DMAC y el módulo de entrada salida cuelgan los cuatro de los mismos tres buses, el de datos, el de direcciones y el de control"> <defs><marker id="of-pta-dmac" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="of-pta2" d="M 0 0 L 10 5 L 0 10 z" /></marker></defs> <ellipse class="of-marca" cx="372" cy="58" rx="72" ry="40" /> <rect class="of-caja of-h-cpu" x="40" y="32" width="104" height="52" rx="4" /> <text class="of-t of-b" x="92" y="64" text-anchor="middle">CPU</text> <rect class="of-caja of-h-mp" x="180" y="32" width="104" height="52" rx="4" /> <text class="of-t of-b" x="232" y="64" text-anchor="middle">Memoria</text> <rect class="of-caja of-h-cac" x="320" y="32" width="104" height="52" rx="4" /> <text class="of-t of-b" x="372" y="64" text-anchor="middle">DMAC</text> <rect class="of-caja of-h-ext" x="460" y="32" width="104" height="52" rx="4" /> <text class="of-t of-b" x="512" y="64" text-anchor="middle">E/S</text> <path class="of-bus" d="M 24 138 L 560 138 L 560 130 L 586 150 L 560 170 L 560 162 L 24 162 L 24 170 L 0 150 L 24 130 Z" /> <text class="of-t of-b of-chico" x="600" y="155" text-anchor="start">Bus de datos</text> <path class="of-bus" d="M 24 194 L 560 194 L 560 186 L 586 206 L 560 226 L 560 218 L 24 218 L 24 226 L 0 206 L 24 186 Z" /> <text class="of-t of-b of-chico" x="600" y="211" text-anchor="start">Bus de direcciones</text> <path class="of-bus" d="M 24 250 L 560 250 L 560 242 L 586 262 L 560 282 L 560 274 L 24 274 L 24 282 L 0 262 L 24 242 Z" /> <text class="of-t of-b of-chico" x="600" y="267" text-anchor="start">Bus de control</text> <path class="of-pata" d="M 64 84 L 64 138" /> <path class="of-pata" d="M 90 84 L 90 194" /> <path class="of-pata" d="M 116 84 L 116 250" /> <path class="of-pata" d="M 204 84 L 204 138" /> <path class="of-pata" d="M 230 84 L 230 194" /> <path class="of-pata" d="M 256 84 L 256 250" /> <path class="of-pata" d="M 344 84 L 344 138" /> <path class="of-pata" d="M 370 84 L 370 194" /> <path class="of-pata" d="M 396 84 L 396 250" /> <path class="of-pata" d="M 484 84 L 484 138" /> <path class="of-pata" d="M 510 84 L 510 194" /> <path class="of-pata" d="M 536 84 L 536 250" /> <text class="of-t of-b of-si" x="330" y="306" text-anchor="start">Flujo de datos</text> <path class="of-marca" d="M 326 300 L 230 218" /> </svg></div><div class="of__nota"><p><strong>La cátedra no da ninguna figura que compare las tres técnicas.</strong> Las fil. 24 a 28 son <strong>texto</strong>: la lista de las 3 estrategias, y después la secuencia de pasos de cada una escrita en palabras. La comparación de arriba es un armado de este sitio sobre ese texto.</p><p>Lo que las filminas <strong>sí dibujan</strong> para este tema es esto: dónde queda el <strong>DMAC</strong>. Y el dibujo es la explicación: la CPU, la memoria, el DMAC y el módulo de E/S <strong>cuelgan los cuatro de los mismos tres buses</strong>. Por eso el DMAC puede hablar con la memoria sin pasar por la CPU, y por eso le tiene que <strong>pedir el bus</strong>.</p><p><strong>El óvalo y «Flujo de datos» son de la cátedra.</strong></p></div><p class="fuentes">Redibujado de: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 44. No es la imagen de la filmina.</p></details></figure>
<!-- diagrama:fin tecnicas-es -->

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 24–28 y 44–52.</p>

## Ventajas y desventajas o comparaciones

### Ventajas e inconvenientes del DMA

**Ventaja principal — la eficiencia.** La CPU **se libera de tener que controlar
la transferencia de los datos**: sólo prepara la transmisión y verifica el
resultado de la misma.

**Desventaja principal — el uso del bus.** Como las transferencias por DMA
**pueden tener mayor prioridad que la CPU**, se puede **degradar el rendimiento
de la CPU** si el DMAC hace uso intensivo del bus.

!!! note "Por qué el problema del bus es menos grave de lo que parece"
    No necesariamente la CPU necesita todo el tiempo el bus:

    - **En computadoras con memoria caché:** la mayor parte del tiempo la CPU
      **lee instrucciones de la caché**, por lo que no necesita usar el bus de
      memoria. El DMAC puede aprovechar esos intervalos para realizar las
      transferencias.
    - **En computadores sin caché:** el procesador **no utiliza el bus en todas
      las fases** de la ejecución de una instrucción. El DMAC puede aprovechar
      las fases en las que la CPU no lo utiliza.

### Ráfaga vs. robo de ciclo

| | **Por ráfagas (*burst*)** | **Por robo de ciclo (*cycle-stealing*)** |
|---|---|---|
| **Qué transfiere por cada toma del bus** | El **bloque completo** | Una **única palabra** |
| **Cuándo libera el bus** | Al terminar todo el bloque | Después de cada palabra |
| **Uso del bus** | Exclusivo del DMAC mientras dura | **Repartido** entre CPU y DMAC |
| **Ventaja** | Transferencia **muy rápida**, limitada sólo por la velocidad del periférico | **No degrada tanto** el rendimiento del sistema y de la CPU |
| **Desventaja** | La CPU **no puede usar el bus con memoria** durante la transferencia → puede degradar el rendimiento | La transferencia **puede tardar un poco más** |

Para transferencias de **múltiples palabras**, la técnica por **robo de ciclo es
la más eficiente**.

### DMA frente a las otras 2 técnicas de gestión de E/S

| | **Programada con espera** | **Por interrupción** | **DMA** |
|---|---|---|---|
| **¿La CPU transfiere cada dato?** | Sí | Sí | **No** |
| **CPU mientras el periférico no está listo** | Ociosa | Puede hacer otra tarea | Puede hacer otra tarea |
| **Rol de la CPU** | Control casi directo de toda la operación | Inicia y atiende cada interrupción | **Sólo prepara la transferencia y verifica el resultado** |
| **Quién es maestro del bus** | La CPU | La CPU | **El DMAC** durante la transferencia |
| **Nivel en la escala de E/S** | 1 | 2 | **3** |

### Canal selector vs. canal multiplexor

| | **Selector** | **Multiplexor** |
|---|---|---|
| **Dispositivos simultáneos** | **1 por vez** | **Varios a la vez** |
| **Mecanismo** | Selecciona un dispositivo y transfiere sobre él | Multiplexa la atención entre los dispositivos seleccionados |
| **Variantes** | — | De **bytes** (de a caracteres) y de **bloques** (intercala bloques de distintos dispositivos) |

<p class="fuentes">Fuente: <code>Teorías/03 Arq clase3 EntradaSalida.pdf</code>, fil. 24, 53–58, 59, 61–64.</p>

## Ejemplo del curso

<!-- TODO: falta en fuentes -->

!!! warning "Sin ejemplo numérico propio de DMA en la teoría"
    La clase 3 desarrolla un ejemplo numérico completo (impresora de 20 ppm y
    disco de 10 MB/s, CPU de 200 MHz y 100 MIPS) **sólo para comparar E/S con
    espera contra E/S por interrupción** —está en la
    [ficha de Entrada/Salida](entrada-salida.md#ejemplo-del-curso)—. Ese ejemplo
    **no se extiende al DMA** en las filminas.

    Lo más cercano a un ejemplo concreto es la mención del **chip 8237** como
    DMAC en el esquema de conexión al bus (fil. 46) y la línea **INT3 del MSX88,
    conectada a la salida del puerto a impresora, identificada como DMA**
    (`Teorías/02 Arq clase2 Interrupciones.pdf`, fil. 45). Ninguna de las dos
    trae un desarrollo que se pueda transcribir como "ejemplo del curso".

## Repaso de este tema

Terminaste de leer. Ahora **producí**, que es lo que se evalúa:

<ul class="pract-repaso">
  <li><a href="../../practica/conceptos/?tema=dma">Armá la respuesta de DMA — Acceso Directo a Memoria</a></li>
  <li><a href="../../practica/conceptos/?tema=dma">Ordená sus secuencias</a></li>
  <li><a href="../../practica/quiz/?tema=dma">Quiz conceptual</a></li>
  <li><a href="../../practica/juego/?tema=dma">Contrarreloj sólo de este tema</a></li>
  <li><a href="../../practica/fichas/?tema=dma">Fichas de recuperación activa</a></li>
</ul>

## Preguntas de final sobre este tema

[:material-help-box: Ver el banco de preguntas de DMA](../finales/temas/dma.md)

## Fuentes citadas

- `Teorías/03 Arq clase3 EntradaSalida.pdf` — 65 filminas, en particular fil.
  44–64. Fuente primaria del tema.
- `Teorías/02 Arq clase2 Interrupciones.pdf` — fil. 45, para la línea INT3 del
  MSX88.

**Referencias que da la propia cátedra** (fil. 65): W. Stallings, 5.ª ed.,
capítulo 6.

<!-- stallings:inicio dma -->
<details class="st__det"><summary><strong>Dónde leer esto en Stallings</strong> <span>(1 capítulo)</span></summary><section class="st" data-tema="dma"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 7</span><span class="st__ct">Entrada/salida</span><span class="st__cp">pp. 207–252</span></p><ul class="st__secs"><li><span class="st__num">7.5</span><span class="st__t">Acceso directo a memoria</span><span class="st__p">p.&nbsp;229</span></li><li><span class="st__num">7.6</span><span class="st__t">Canales y procesadores de E/S</span><span class="st__p">p.&nbsp;235</span></li></ul><p class="st__nota">7.5 trae el robo de ciclo y las tres configuraciones del DMAC (bus único, bus único con DMAC integrado, bus de E/S).</p></div><p class="st__ojo">El <strong>ejemplo numérico de DMA</strong> que falta en las fichas está en el libro como los problemas <strong>7.12 y 7.13 (pp. 270–273)</strong>, pero <strong>sin resolución</strong>. Sirven como ejercicio, no como ejemplo resuelto.</p></section></details>
<!-- stallings:fin dma -->
