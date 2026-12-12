# Memoria caché

<!-- audio:inicio memoria-cache -->
<div class="audio" data-slug="memoria-cache"><p class="audio__cab"><strong>Escuchar esta ficha</strong><span class="audio__dur">18:11</span></p><audio class="audio__el" controls preload="none" src="/final-arquitectura-de-computadoras/audio/memoria-cache.mp3"></audio><script type="application/json" class="audio__datos">{"slug": "memoria-cache", "capitulos": [{"t": 0.0, "titulo": "Memoria caché"}, {"t": 1.89, "titulo": "Definición"}, {"t": 36.15, "titulo": "Desarrollo"}, {"t": 586.62, "titulo": "Diagrama"}, {"t": 801.64, "titulo": "Ventajas y desventajas o comparaciones"}, {"t": 845.18, "titulo": "Ejemplo del curso"}, {"t": 1049.78, "titulo": "Repaso de este tema"}, {"t": 1055.21, "titulo": "Preguntas de final sobre este tema"}, {"t": 1067.87, "titulo": "Fuentes citadas"}], "anexo": [{"id": "ac-tabla-1", "tipo": "tabla", "cols": ["Nivel", "Descripción", "Velocidad orientativa", "Tamaño orientativo"]}, {"id": "ac-tabla-2", "tipo": "tabla", "cols": ["Nivel", "Administrado por"]}, {"id": "ac-tabla-3", "tipo": "tabla", "cols": ["ACIERTO (hit)", "FALLO (miss)"]}, {"id": "ac-formula-1", "tipo": "formula", "texto": "tCPU = (1 − TF) × taccesoMC + TF × PF"}, {"id": "ac-tabla-4", "tipo": "tabla", "cols": ["#", "Consideración", "Qué hay que tener en cuenta"]}, {"id": "ac-tabla-5", "tipo": "tabla", "cols": ["#", "Algoritmo", "Qué reemplaza", "Requisitos"]}, {"id": "ac-tabla-6", "tipo": "tabla", "cols": ["Write-through (escritura inmediata)", "Write-back (post-escritura)"]}, {"id": "ac-tabla-7", "tipo": "tabla", "cols": ["No-write allocate", "Write allocate"]}, {"id": "ac-tabla-8", "tipo": "tabla", "cols": ["Directa", "Totalmente asociativa", "Asociativa por conjuntos"]}, {"id": "ac-formula-2", "tipo": "formula", "texto": "ttotal = tcpu + tmem_inst + tmem_datos"}, {"id": "ac-formula-3", "tipo": "formula", "texto": "tmem_inst = N.º accesosIns × (taccesoCI + TFCI · PFMI)"}, {"id": "ac-formula-4", "tipo": "formula", "texto": "tmem_datos = N.º accesosDat × (taccesoCD + TFCD · PFMD)"}, {"id": "ac-tabla-9", "tipo": "tabla", "cols": ["Caché de instrucciones (CI)", "Caché de datos (CD)"]}, {"id": "ac-formula-5", "tipo": "formula", "texto": "tmem_inst = 100 × (0 + 0,04 × 100 ns) = 400 ns"}, {"id": "ac-formula-6", "tipo": "formula", "texto": "tmem_datos = 25 × (0 + 0,06 × 115 ns) = 172,5 ns"}, {"id": "ac-formula-7", "tipo": "formula", "texto": "ttotal = 50 ns + 400 ns + 172,5 ns = 622,5 ns"}, {"id": "ac-tabla-10", "tipo": "tabla", "cols": ["Política", "Reparto de bits"]}, {"id": "ac-tabla-11", "tipo": "tabla", "cols": ["Política", "Reparto de los 24 bits", "Organización de la caché"]}, {"id": "ac-tabla-12", "tipo": "tabla", "cols": ["Caché de datos", "Caché de instrucciones"]}]}</script><details class="audio__anexo"><summary><strong>Anexo</strong> <span>lo que el audio no puede leer (19 cosas)</span></summary><ol class="audio__lista"><li><a class="audio__nx" href="#ac-tabla-1">Tabla 1</a><span class="audio__que">Nivel · Descripción · Velocidad orientativa · Tamaño orientativo</span><span class="audio__donde">La pirámide de la jerarquía</span></li><li><a class="audio__nx" href="#ac-tabla-2">Tabla 2</a><span class="audio__que">Nivel · Administrado por</span><span class="audio__donde">La pirámide de la jerarquía</span></li><li><a class="audio__nx" href="#ac-tabla-3">Tabla 3</a><span class="audio__que">ACIERTO (hit) · FALLO (miss)</span><span class="audio__donde">Funcionamiento: acierto y fallo</span></li><li><a class="audio__nx" href="#ac-formula-1">Fórmula 1</a><span class="audio__que"><code>tCPU = (1 − TF) × taccesoMC + TF × PF</code></span><span class="audio__donde">Tiempo de acceso promedio</span></li><li><a class="audio__nx" href="#ac-tabla-4">Tabla 4</a><span class="audio__que"># · Consideración · Qué hay que tener en cuenta</span><span class="audio__donde">Consideraciones de diseño de la caché</span></li><li><a class="audio__nx" href="#ac-tabla-5">Tabla 5</a><span class="audio__que"># · Algoritmo · Qué reemplaza · Requisitos</span><span class="audio__donde">Políticas de reemplazo</span></li><li><a class="audio__nx" href="#ac-tabla-6">Tabla 6</a><span class="audio__que">Write-through (escritura inmediata) · Write-back (post-escritura)</span><span class="audio__donde">Políticas de escritura</span></li><li><a class="audio__nx" href="#ac-tabla-7">Tabla 7</a><span class="audio__que">No-write allocate · Write allocate</span><span class="audio__donde">Políticas de escritura</span></li><li><a class="audio__nx" href="#ac-tabla-8">Tabla 8</a><span class="audio__que">Directa · Totalmente asociativa · Asociativa por conjuntos</span><span class="audio__donde">Comparación de las 3 correspondencias</span></li><li><a class="audio__nx" href="#ac-formula-2">Fórmula 2</a><span class="audio__que"><code>ttotal = tcpu + tmem_inst + tmem_datos</code></span><span class="audio__donde">Análisis cuantitativo del impacto de los fallos</span></li><li><a class="audio__nx" href="#ac-formula-3">Fórmula 3</a><span class="audio__que"><code>tmem_inst = N.º accesosIns × (taccesoCI + TFCI · PFMI)</code></span><span class="audio__donde">Análisis cuantitativo del impacto de los fallos</span></li><li><a class="audio__nx" href="#ac-formula-4">Fórmula 4</a><span class="audio__que"><code>tmem_datos = N.º accesosDat × (taccesoCD + TFCD · PFMD)</code></span><span class="audio__donde">Análisis cuantitativo del impacto de los fallos</span></li><li><a class="audio__nx" href="#ac-tabla-9">Tabla 9</a><span class="audio__que">Caché de instrucciones (CI) · Caché de datos (CD)</span><span class="audio__donde">Caso 2 — tasas de fallo realistas</span></li><li><a class="audio__nx" href="#ac-formula-5">Fórmula 5</a><span class="audio__que"><code>tmem_inst = 100 × (0 + 0,04 × 100 ns) = 400 ns</code></span><span class="audio__donde">Caso 2 — tasas de fallo realistas</span></li><li><a class="audio__nx" href="#ac-formula-6">Fórmula 6</a><span class="audio__que"><code>tmem_datos = 25 × (0 + 0,06 × 115 ns) = 172,5 ns</code></span><span class="audio__donde">Caso 2 — tasas de fallo realistas</span></li><li><a class="audio__nx" href="#ac-formula-7">Fórmula 7</a><span class="audio__que"><code>ttotal = 50 ns + 400 ns + 172,5 ns = 622,5 ns</code></span><span class="audio__donde">Caso 2 — tasas de fallo realistas</span></li><li><a class="audio__nx" href="#ac-tabla-10">Tabla 10</a><span class="audio__que">Política · Reparto de bits</span><span class="audio__donde">Comparación de las 3 políticas de asignación con los mismos datos</span></li><li><a class="audio__nx" href="#ac-tabla-11">Tabla 11</a><span class="audio__que">Política · Reparto de los 24 bits · Organización de la caché</span><span class="audio__donde">Comparación de las 3 políticas de asignación con los mismos datos</span></li><li><a class="audio__nx" href="#ac-tabla-12">Tabla 12</a><span class="audio__que">Caché de datos · Caché de instrucciones</span><span class="audio__donde">Cachés reales</span></li></ol></details></div>
<!-- audio:fin memoria-cache -->

## Definición

**La memoria caché es una memoria pequeña y muy rápida, que se ubica entre la
memoria principal y la CPU.** Puede localizarse en un chip separado o dentro de
la CPU, o en ambos lugares. **Contiene algunos sectores (bloques) de la memoria
principal.**

Es uno de los niveles de la **jerarquía de memoria**, que a su vez es *un método
de administración del almacenamiento de la información estructurado en varios
niveles ubicados físicamente en distintos lugares, con tecnologías, costos,
tamaños y velocidades distintas*. De esta manera los programadores "creen"
disponer de cantidades casi "ilimitadas" de memoria a un costo accesible, y con
velocidades cercanas a las de una memoria "ultrarrápida".

<p class="fuentes">Fuente: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 9, 16.</p>

## Desarrollo

### Por qué existe la jerarquía de memoria

En el diseño de la memoria existe un **compromiso entre capacidad, velocidad y
costo**. Una memoria ideal sería aquella que es **infinitamente grande**, con un
**tiempo de acceso sumamente pequeño (casi 0)** y un **costo relativamente bajo**.

Durante años se ha cumplido que:

- La **velocidad del procesador** aproximadamente se ha **duplicado cada 18
  meses** (casi sin variar su precio), medido en cantidad de instrucciones
  ejecutadas por segundo.
- Se ha **cuadruplicado el tamaño de la memoria cada 36 meses** (al mismo
  precio), pero **su velocidad aumenta a razón de un 10 % anual**.
- **El desbalance entre la velocidad del procesador y la de la memoria ha
  generado una brecha que ha crecido a lo largo del tiempo.**

En el diagrama temporal 1980–2000 que muestra la teoría, la CPU crece al 60 %
anual (2× cada 1,5 años) siguiendo la **ley de Moore**, mientras la DRAM crece al
9 % anual (2× cada 10 años); la **separación de rendimiento procesador-memoria
crece un 50 % por año**.

Para compensar este desbalance **sin impactar fuertemente en el costo** del
subsistema, se implementa la memoria como una **organización jerárquica**
compuesta por varios tipos de dispositivos. En las computadoras actuales los
diferentes tipos de memorias **actúan coordinadamente y no separadas**; esa
interacción permite un comportamiento global **equivalente al que tendría una
memoria única, grande y rápida**.

### La pirámide de la jerarquía

La jerarquía de memoria se puede pensar como una **pirámide de múltiples capas o
niveles**, de diferentes tamaños y velocidades. **Niveles principales:**

| Nivel | Descripción | Velocidad orientativa | Tamaño orientativo |
|---|---|---|---|
| **Registros** | Dentro del datapath del procesador | ~0,25's ns | ~100 B |
| **Caché** (on-chip / 2.º nivel, SRAM) | RAM de muy alta velocidad | 1's – 10's ns | KB – MB |
| **Memoria principal** (DRAM) | RAM de alta velocidad | 100's ns | MB – GB |
| **Almacenamiento secundario** (disco) | Memoria virtual o secundaria, medios magnéticos/ópticos | 10.000.000's ns (10's ms) | GB |
| **Almacenamiento terciario** (cinta) | — | 10.000.000.000's ns (10's s) | TB |

**A medida que nos alejamos de la CPU, los niveles son más grandes, más lentos y
más baratos** que los niveles previos (o superiores) en la jerarquía: de ahí la
forma de pirámide.

**Objetivos principales de una jerarquía de memoria:**

- **Maximizar tamaño:** idealmente disponer de una "capacidad ilimitada",
  equiparada al tamaño del **nivel más grande**.
- **Optimizar velocidad:** simular que se dispone de un banco de memoria
  "ultrarrápida", próximo a la velocidad del **nivel más rápido**.
- **Minimizar el costo total:** implementar una memoria a un costo cercano al del
  **nivel más lento**.

**Propiedades que debe cumplir para comportarse como una jerarquía integrada:**

- **Inclusión:** los datos almacenados en un nivel han de estar **también
  almacenados en los niveles inferiores** a él.
- **Coherencia:** las copias de la misma información en los distintos niveles
  deben **contener los mismos valores**.

**Quién administra cada nivel:**

| Nivel | Administrado por |
|---|---|
| **Registros** | El **compilador**. El programador no interviene, porque en los lenguajes de programación no son visibles (con algunas excepciones) |
| **Caché** | **Por hardware** |
| **Memoria principal** | Hardware, sistema operativo, o el programador (archivos) |

### Organización de la caché en bloques

- La información contenida en la caché se organiza en **bloques** (también
  llamados **ranuras**) de **longitud fija**: por ejemplo 8, 16 o 32 bytes.
- En los bloques de la caché se copian **algunos bloques de idéntico tamaño de la
  memoria principal**.
- La **cantidad de bloques copiados** depende del tamaño de la memoria caché y
  del bloque.
- **Cada ranura tiene asociada una etiqueta** para identificar el bloque de
  memoria que tiene copiado.
- **El conjunto de etiquetas forma el *directorio* de la caché.**

### Funcionamiento: acierto y fallo

1. Cuando la CPU necesita un dato, **genera 1 dirección de memoria**.
2. **La caché "intercepta" esa dirección** y determina si tiene ese dato. Pueden
   ocurrir 2 situaciones:

| | **ACIERTO (*hit*)** | **FALLO (*miss*)** |
|---|---|---|
| **Qué pasa** | Se encuentra en la caché el dato solicitado y **se lo envía a la CPU a la velocidad de la caché** | No se encuentra: **se trae el bloque que contiene esa dirección** desde la memoria principal, y la caché entrega el dato requerido a la CPU |
| **De qué depende la velocidad del acceso** | Del **tiempo de acceso de la caché** (relativamente muy corto) | Del **tiempo de acceso de la memoria principal** (relativamente largo) |

Los **fallos de caché se gestionan mediante hardware** y causan que **el
procesador se detenga hasta que el dato esté disponible**. Esta acción requiere un
tiempo determinado.

El **tiempo para servir un fallo** depende de dos parámetros de la memoria
principal:

- **Latencia:** el tiempo necesario para **completar un acceso** a memoria.
  Depende de la memoria.
- **Ancho de banda:** la velocidad a la cual se puede transferir el dato, es
  decir, la **cantidad de información por unidad de tiempo** que puede
  transferirse desde/hacia la memoria. **Depende de la velocidad del bus.**

!!! note "En un procesador segmentado"
    En un procesador con segmentación del cauce se dispone de **un ciclo de reloj
    para el acceso a memoria**. Ese tiempo debe ser suficiente para el acceso a la
    memoria caché. **En caso de fallo, el acceso a la memoria principal requiere
    varios ciclos extra.**
    [Ver segmentación de cauce](segmentacion.md).

<!-- practica:inicio INL-CAC-01 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-CAC-01"></div>
<script type="application/json" id="in-INL-CAC-01">{"items":[{"id":"INL-CAC-01","tema":"memoria-cache","tema_nombre":"Memoria caché","consigna":"Ante un FALLO, ¿qué se trae desde la memoria principal?","opciones":[{"texto":"Sólo la palabra pedida, para no desperdiciar espacio.","explicacion":"Se trae el BLOQUE completo. Traer sólo la palabra desaprovecharía la localidad espacial."},{"texto":"El bloque completo que contiene esa dirección.","explicacion":"Correcto, y después la caché entrega el dato requerido a la CPU."},{"texto":"Todo el grupo de la memoria principal.","explicacion":"El grupo es una noción de la correspondencia directa para armar el tag, no la unidad de transferencia."},{"texto":"Nada: el dato se lee directo de la MP sin pasar por la caché.","explicacion":"Eso ocurre en escritura con no-write allocate, no en una lectura con fallo."}],"correctas":[1],"fuente":"Teorías/07 Arq clase7 Memoria.pdf, fil. 17–27."}],"temas":[]}</script>
<!-- practica:fin INL-CAC-01 -->

### Los 2 principios en que se basa la caché

La eficiencia del uso de la caché depende de la **cantidad de veces que
"acierta"**. Esa tasa de aciertos **no necesariamente tiene que ser proporcional
al tamaño de la caché** —que es miles de veces más chico que el de la memoria
principal—. La razón tiene que ver con el **comportamiento de los programas**,
que se apoya en 2 principios **de carácter empírico**:

- **Principio de localidad temporal de las referencias:** *es altamente probable
  que los elementos de memoria referenciados recientemente (datos o
  instrucciones) vuelvan a ser referenciados en el corto tiempo.*
- **Principio de localidad espacial de las referencias:** *es altamente probable
  que los próximos elementos de memoria referenciados estén en las proximidades
  de los últimos referenciados.*

<!-- practica:inicio INL-CAC-02 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-CAC-02"></div>
<script type="application/json" id="in-INL-CAC-02">{"items":[{"id":"INL-CAC-02","tema":"memoria-cache","tema_nombre":"Memoria caché","consigna":"¿Cuál de los 2 principios justifica traer un bloque entero y no sólo la palabra?","opciones":[{"texto":"Localidad temporal.","explicacion":"La temporal dice que lo referenciado recientemente vuelve a referenciarse pronto: justifica RETENER, no traer vecinos."},{"texto":"Localidad espacial.","explicacion":"Correcto: es altamente probable que los próximos elementos estén en las proximidades de los últimos referenciados."},{"texto":"Ninguno: es por el ancho del bus.","explicacion":"El ancho de banda influye en la penalización por fallo, pero el fundamento del bloque es la localidad espacial."},{"texto":"Los dos por igual, son intercambiables.","explicacion":"Son distintos, y la teoría los enuncia por separado como principios empíricos."}],"correctas":[1],"fuente":"Teorías/07 Arq clase7 Memoria.pdf, fil. 28–32."}],"temas":[]}</script>
<!-- practica:fin INL-CAC-02 -->

### Tiempo de acceso promedio

El tiempo de acceso promedio de la CPU es el promedio del tiempo que tarda en
obtener los datos buscados en memoria, compuesto por accesos a la caché y accesos
a la memoria principal:

> **t<sub>CPU</sub> = (1 − TF) × t<sub>accesoMC</sub> + TF × PF**

- **TF** es la **tasa de fallos**: `número de fallos / número total de accesos`.
- **PF** es la **penalización por fallo**, es decir el tiempo "gastado" en acceder
  a la memoria principal (*t*<sub>accesoMP</sub>).

**Para mejorar las prestaciones hay que reducir *t*<sub>accesoMC</sub>, TF y PF.**

### Consideraciones de diseño de la caché

| # | Consideración | Qué hay que tener en cuenta |
|---|---|---|
| **1** | **Tamaño de la caché** | Debe ser **suficientemente grande** para contener la mayor cantidad posible de información, **pero no demasiado grande** porque el tamaño impacta en la velocidad (*t*<sub>accesoMC</sub>) y en el costo. |
| **2** | **Tamaño del bloque o ranura** | **Muy importante en la tasa de aciertos.** Debe ser suficientemente grande para aprovechar al máximo las referencias cercanas: al aumentar el tamaño **mejora la tasa de aciertos hasta un cierto tamaño**; después de eso, aumentarlo **no mejora**. Por otra parte, al aumentar el tamaño del bloque **hay menos bloques de la MP en la caché**, lo que tiende a **aumentar la tasa de fallos** y la **penalización por fallo** —son más palabras a transferir entre MP y caché—. **Existe un valor óptimo.** |
| **3** | **Costo** | **Crece fuertemente con el tamaño** de la memoria, y es **significativamente grande cuando la caché está incluida en el chip** que contiene el procesador. |
| **4** | **Niveles de caché** | Puede ser una sola (1 nivel) o estar dividida en **varias unidades (múltiples niveles)**, por lo general con **distintos tamaños**: el **L1 muy pequeño y ultrarrápido**, el **L2 un poco más grande y lento**. |
| **5** | **Separación de caché de instrucciones y de operandos** | El mecanismo de acceso a las instrucciones es **distinto** al de los datos, por lo que las estrategias para obtener una alta tasa de aciertos son distintas en cada caso. Es posible **mejorar la tasa de aciertos general** dividiendo la caché en una de instrucciones y una de datos, con **distintas características**: distintos tamaños y políticas de acceso y reemplazo. |

### Los 4 puntos a definir en el diseño de la caché

1. **Organización:** tamaño de la caché, cantidad y tamaño de bloques.
2. **Política de asignación:** el tipo de **función de correspondencia** entre los
   bloques de la memoria principal y los bloques o ranuras de la caché.
3. **Política de reemplazo:** los **algoritmos para reemplazar bloques** en la
   caché.
4. **Política de escritura:** los **mecanismos de escritura** en memoria
   principal.

### Políticas de asignación — las 3 correspondencias

Las políticas de asignación son las **funciones de mapeo** que definen la forma en
que se van a asignar los bloques de la memoria principal en la memoria caché. Las
más empleadas:

- **Correspondencia totalmente asociativa:** un bloque puede almacenarse
  **libremente en cualquier lugar** de la caché.
- **Correspondencia directa:** un bloque **sólo puede estar almacenado en un
  lugar fijo** de la caché.
- **Correspondencia asociativa por conjuntos:** un bloque puede almacenarse en un
  **conjunto restringido de lugares** de la caché.

=== "Totalmente asociativa"

    **Campos de la dirección de memoria — 2:**

    - **Tag:** el número de bloque en la memoria principal.
    - **Word:** el número de palabra dentro del bloque.

    **Operación.** El tag es comparado **simultáneamente con todas las etiquetas
    de la caché**, que identifican qué bloques de la MP están asignados a ella
    —las etiquetas forman el *directorio*—. Si la comparación da un **acierto**,
    el dato se busca en la caché; si da una **falla**, el dato se trae de la
    memoria principal.

    **Conclusiones:**

    - Un bloque de MP puede colocarse en **cualquier línea** de la caché.
    - La etiqueta identifica **unívocamente** un bloque de memoria.
    - **Todas las etiquetas se examinan** para buscar una coincidencia. Para esa
      búsqueda se requiere una **memoria asociativa (CAM, memoria de acceso por
      contenido)** para implementar el directorio.
    - **La implementación del directorio es compleja y costosa.**
    - Permite **libertad absoluta** para la asignación y el reemplazo de bloques.

=== "Directa"

    **Campos de la dirección de memoria — 3:**

    - **Tag:** el número de **grupo** en la memoria principal.
    - **Line:** el número de **bloque dentro del grupo**.
    - **Word:** el número de **palabra dentro del bloque**.

    **Operación.** El tag es comparado **con la etiqueta de la caché
    correspondiente al número de línea** —hay tantas líneas en la caché como
    bloques por grupo en la MP—. Acierto → el dato se busca en la caché; falla →
    se trae de la memoria principal.

    **Conclusiones:**

    - Un bloque de MP puede colocarse en **una única línea** de la caché:

        > N.º línea caché = N.º bloque referenciado **"en módulo"** N.º líneas caché

    - La etiqueta **sólo contiene el número de grupo** de la MP asignado a esa
      línea.
    - **Muy simple de implementar y poco costosa.**
    - Rendimiento **aceptable, aunque a veces puede ser malo**: por ejemplo, si un
      programa accede **repetidamente a dos bloques distintos de MP que se
      corresponden con la misma línea**, las pérdidas de caché (desaciertos) serán
      muy grandes.

=== "Asociativa por conjuntos"

    **Campos de la dirección de memoria — 3:**

    - **Tag / grupo**
    - **Conjunto**
    - **Palabra** dentro del bloque

    **Conclusiones:**

    - Un bloque de MP puede colocarse en **bloques determinados** de la caché. La
      caché se divide en un número de **conjuntos N (N vías**, con N = 2, 4,
      8…**)**.
    - **Cada conjunto contiene un número de líneas o ranuras.**
    - Un bloque determinado corresponderá a **alguna línea o ranura de un conjunto
      determinado**.
    - **En general, la función asociativa por conjuntos combina lo mejor de las
      otras dos correspondencias** (asociativa y directa).

<!-- practica:inicio INL-CAC-03 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-CAC-03"></div>
<script type="application/json" id="in-INL-CAC-03">{"items":[{"id":"INL-CAC-03","tema":"memoria-cache","tema_nombre":"Memoria caché","consigna":"¿Cuántos campos tiene la dirección en cada correspondencia?","opciones":[{"texto":"Asociativa 3, directa 2, por conjuntos 3.","explicacion":"Invertido: la asociativa es la que tiene 2 (tag y word)."},{"texto":"Las tres tienen 3 campos.","explicacion":"La totalmente asociativa tiene 2: como el bloque va a cualquier lado, no hace falta un campo que fije la posición."},{"texto":"Asociativa 2, directa 3, por conjuntos 3.","explicacion":"Correcto. Asociativa: tag + word. Directa: tag + line + word. Conjuntos: tag + conjunto + palabra."},{"texto":"Asociativa 2, directa 2, por conjuntos 3.","explicacion":"La directa tiene 3: necesita el campo line para saber en qué línea fija va el bloque."}],"correctas":[2],"fuente":"Teorías/07 Arq clase7 Memoria.pdf, fil. 42–55."},{"id":"INL-CAC-03","tema":"memoria-cache","tema_nombre":"Memoria caché","consigna":"¿Por qué la correspondencia directa NO necesita política de reemplazo?","opciones":[{"texto":"Porque hay una sola línea posible para cada bloque: no hay elección que hacer.","explicacion":"Correcto. La asignación es fija, así que indefectiblemente se reemplaza el que está en esa ranura."},{"texto":"Porque en la directa no se producen fallos.","explicacion":"Sí se producen, y pueden ser muchísimos si dos bloques caen en la misma línea."},{"texto":"Porque usa LRU por defecto.","explicacion":"LRU es para la asociativa y la de conjuntos, donde sí hay varias líneas candidatas."}],"correctas":[0],"fuente":"Teorías/07 Arq clase7 Memoria.pdf, fil. 56–60."}],"temas":[]}</script>
<!-- practica:fin INL-CAC-03 -->

### Políticas de reemplazo

Cuando hay un fallo de acceso a la caché **se debe traer un bloque desde la
memoria principal y almacenarlo** en la caché. El lugar donde va a ser ubicado
requiere **reemplazar un bloque existente**. Las distintas estrategias son las
**políticas de reemplazo de bloque**.

**En correspondencia directa no hay elección:** la asignación de bloques de MP a
bloques de la caché **es fija**. Sólo hay **una posible línea** para cada bloque,
por lo tanto, si se requiere traer un nuevo bloque, **indefectiblemente
reemplazará el que está usando esa ranura actualmente**.

**Para las asignaciones asociativa y asociativa por conjuntos** hay varios
algoritmos. **Todos deben implementarse en hardware, por razones de velocidad:**

| # | Algoritmo | Qué reemplaza | Requisitos |
|---|---|---|---|
| **1** | **LRU** — menos usado recientemente | El bloque que **lleva más tiempo sin utilizarse** | Requiere **controles de tiempos**. **Aprovecha la localidad temporal.** Válido en asociativas por conjunto, donde por cada ranura se agrega un **bit de USE** para identificar el usado recientemente |
| **2** | **FIFO** — primero en entrar, primero en salir | El bloque que **entró antes** en la caché | Requiere **controles de acceso** para identificar el orden en que ingresaron |
| **3** | **LFU** — menos frecuentemente usado | La línea que ha experimentado **menos referencias** | Requiere **controles de uso** |
| **4** | **Aleatoria** | Una línea **al azar** | — |

### Políticas de escritura

Cuando la CPU tiene que almacenar ("escribir") un resultado en memoria puede
hacerlo tanto en un **acierto** —la dirección donde se va a guardar el dato está
en un bloque de la caché— como en un **fallo** —no está—.

En cualquiera de las 2 situaciones **se debe evitar inconsistencia de información
entre las memorias principal y caché** durante los procesos de escritura: aun
escribiéndose el dato en la caché, **el correspondiente bloque de la MP debe ser
actualizado en algún momento**.

Además, a veces un **módulo de E/S puede tener acceso directo a la memoria
principal** y requerir información que fue modificada en la caché. Y en
**arquitecturas complejas (procesadores paralelos) múltiples CPU pueden tener
cachés individuales**.

Las políticas son **distintas en aciertos que en fallos**.

=== "En acierto"

    | | **Write-through (escritura inmediata)** | **Write-back (post-escritura)** |
    |---|---|---|
    | **Mecanismo** | Se actualizan **simultáneamente** la posición de la caché y la de la memoria principal | La información **sólo se actualiza en la caché** y se escribe la memoria **cuando se reemplaza el bloque** |
    | **Requiere** | — | Un **bit de "sucio"** en el bloque, para indicar cuándo se lo escribió |
    | **Inconveniente** | **Aumenta el tráfico** con la memoria principal. Puede haber **retrasos durante múltiples escrituras** | Como la MP se actualiza en el reemplazo, **puede contener información errónea en algún momento** |

=== "En fallo"

    | | **No-write allocate** | **Write allocate** |
    |---|---|---|
    | **Mecanismo** | Se escribe **directamente en la memoria principal**. La caché se usa **sólo en las lecturas**: el bloque no se lleva a la caché mientras no se lo tenga que leer | El bloque requerido **primero se copia en la caché** y luego se escribe (en la caché) |
    | **Se combina habitualmente con** | **write-through** | **write-back** |

<p class="fuentes">Fuente: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 3–15, 17–27, 28–32, 41, 42–55, 56–60, 61–64.</p>

<!-- practica:inicio INL-CAC-04 -->
!!! question "Comprobación rápida"
    Antes de seguir leyendo, contestá esto. Si fallás, releé la sección de arriba: es más barato ahora que en el examen.

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-CAC-04"></div>
<script type="application/json" id="in-INL-CAC-04">{"items":[{"id":"INL-CAC-04","tema":"memoria-cache","tema_nombre":"Memoria caché","consigna":"¿Cuál es el inconveniente de write-back, y con qué política de fallo se combina?","opciones":[{"texto":"Aumenta el tráfico con la MP; se combina con no-write allocate.","explicacion":"Las dos mitades son de write-through."},{"texto":"Aumenta el tráfico con la MP; se combina con write allocate.","explicacion":"El aumento de tráfico es de write-through, no de write-back."},{"texto":"La MP puede quedar desactualizada; se combina con no-write allocate.","explicacion":"El inconveniente está bien, pero no-write allocate se combina con write-through."},{"texto":"La MP puede quedar desactualizada; se combina con write allocate.","explicacion":"Correcto. Como la MP se actualiza recién al reemplazar el bloque, puede contener información errónea en algún momento."}],"correctas":[3],"fuente":"Teorías/07 Arq clase7 Memoria.pdf, fil. 61–64."}],"temas":[]}</script>
<!-- practica:fin INL-CAC-04 -->

## Diagrama

### Jerarquía de memoria

<!-- diagrama:inicio jerarquia-memoria -->
<figure class="dg" data-esquema="jerarquia-memoria" aria-label="Diagrama: Jerarquía de memoria"><div class="dg__titulo"><p class="dg__mnemo">Una pirámide: para arriba, más rápido, más caro y más chico.</p></div><div class="dg__parte dg-piramide"><div class="dg__piram" style="--n:5"><p class="dg__eje dg__eje--a">↑ más rápido · más caro · más chico</p><div class="dg__nodos"><div class="dg__n" data-rol="clave" style="--i:0;--n:5;--h:2"><div class="dg__cab"><span class="dg__r">Registros</span><span class="dg__c">~100 B</span></div><div class="dg__d"><p>Dentro del <strong>datapath</strong>. Los administra <strong>el compilador</strong>.</p></div></div><div class="dg__n" data-rol="neutro" data-eco="Caché" style="--i:1;--n:5;--h:28"><div class="dg__cab"><span class="dg__r">Caché</span><span class="dg__c">SRAM · 1's–10's ns · KB–MB</span></div><div class="dg__d"><p>RAM de <strong>muy alta velocidad</strong>. La administra <strong>el hardware</strong>.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:2;--n:5;--h:48"><div class="dg__cab"><span class="dg__r">Memoria principal</span><span class="dg__c">DRAM · 100's ns · MB–GB</span></div><div class="dg__d"><p>RAM de <strong>alta velocidad</strong>. La administran <strong>el hardware, el sistema operativo o el programador</strong>.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:3;--n:5;--h:200"><div class="dg__cab"><span class="dg__r">Almacenamiento secundario</span><span class="dg__c">disco · 10's ms · GB</span></div><div class="dg__d"><p><strong>Memoria virtual</strong>: medios magnéticos y ópticos. 10.000.000's de ns.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:4;--n:5;--h:265"><div class="dg__cab"><span class="dg__r">Almacenamiento terciario</span><span class="dg__c">cinta · 10's s · TB</span></div><div class="dg__d"><p>10.000.000.000's de ns.</p></div></div></div><p class="dg__eje dg__eje--b">más lento · más barato · más grande ↓</p></div></div><div class="dg__nota"><p><strong>Los 3 objetivos de la jerarquía</strong></p><ul><li><strong>Maximizar el tamaño:</strong> capacidad equiparada a la del nivel más grande</li><li><strong>Optimizar la velocidad:</strong> próxima a la del nivel más rápido</li><li><strong>Minimizar el costo total:</strong> cercano al del nivel más lento</li></ul></div><div class="dg__nota"><p><strong>Las 2 propiedades que debe cumplir</strong></p><ul><li><strong>Inclusión:</strong> los datos de un nivel están también en los inferiores</li><li><strong>Coherencia:</strong> las copias en distintos niveles tienen los mismos valores</li></ul></div><p class="fuentes">Fuente: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 8, 10, 11, 15.</p><details class="of__caja"><summary><strong>Como lo dio la cátedra</strong> <span>la fil. 11, que NO es una pirámide</span></summary><div class="of__marco"><svg class="of of--ancha" viewBox="0 0 700 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Jerarquía de memoria como la da la cátedra: un embudo que se abre desde el procesador hacia el almacenamiento terciario, con la velocidad y el tamaño de cada nivel debajo"> <path class="of-embudo" d="M 250 262 L 600 70" /> <path class="of-embudo" d="M 250 262 L 600 292" /> <rect class="of-caja of-h-cpu" x="20" y="60" width="230" height="202" rx="4" /> <text class="of-t of-b" x="135" y="78" text-anchor="middle">Processor</text> <rect class="of-caja of-h-cpu" x="40" y="86" width="196" height="34" rx="3" /> <text class="of-t of-b" x="138" y="108" text-anchor="middle">Control</text> <rect class="of-caja of-h-cpu" x="40" y="132" width="196" height="112" rx="3" /> <text class="of-t of-b" x="88" y="222" text-anchor="middle">Datapath</text> <rect class="of-caja of-h-reg" x="146" y="140" width="34" height="96" rx="3" /> <text class="of-t of-b of-vert" x="163" y="188" text-anchor="middle" transform="rotate(-90 163 188)">Registers</text> <rect class="of-caja of-h-cac" x="190" y="140" width="38" height="96" rx="3" /> <text class="of-t of-b of-vert" x="209" y="188" text-anchor="middle" transform="rotate(-90 209 188)">On-Chip Cache</text> <rect class="of-caja of-h-cac" x="276" y="126" width="82" height="110" rx="3" /> <text class="of-t of-b" x="317" y="166" text-anchor="middle">Second</text> <text class="of-t of-b" x="317" y="182" text-anchor="middle">Level Cache</text> <text class="of-t of-b" x="317" y="198" text-anchor="middle">(SRAM)</text> <rect class="of-caja of-h-mp" x="378" y="114" width="90" height="134" rx="3" /> <text class="of-t of-b" x="423" y="166" text-anchor="middle">Main</text> <text class="of-t of-b" x="423" y="182" text-anchor="middle">Memory</text> <text class="of-t of-b" x="423" y="198" text-anchor="middle">(DRAM)</text> <rect class="of-caja of-h-dis" x="490" y="94" width="92" height="174" rx="3" /> <text class="of-t of-b" x="536" y="166" text-anchor="middle">Secondary</text> <text class="of-t of-b" x="536" y="182" text-anchor="middle">Storage</text> <text class="of-t of-b" x="536" y="198" text-anchor="middle">(Disk)</text> <rect class="of-caja of-h-cin" x="600" y="70" width="90" height="222" rx="3" /> <text class="of-t of-b" x="645" y="166" text-anchor="middle">Tertiary</text> <text class="of-t of-b" x="645" y="182" text-anchor="middle">Storage</text> <text class="of-t of-b" x="645" y="198" text-anchor="middle">(Tape)</text> <text class="of-t of-b" x="20" y="340">Velocidad <tspan class="of-mini">(ns)</tspan>:</text> <text class="of-t of-b of-dato" x="163" y="340" text-anchor="middle">1's</text> <text class="of-t of-b of-dato" x="317" y="340" text-anchor="middle">10's</text> <text class="of-t of-b of-dato" x="423" y="340" text-anchor="middle">100's</text> <text class="of-t of-b of-dato" x="536" y="332" text-anchor="middle">10.000.000's</text> <text class="of-t of-b of-dato" x="536" y="350" text-anchor="middle">(10's ms)</text> <text class="of-t of-b of-dato" x="645" y="332" text-anchor="middle">10.000.000.000's</text> <text class="of-t of-b of-dato" x="645" y="350" text-anchor="middle">(10s seg)</text> <text class="of-t of-b" x="20" y="392">Tamaño <tspan class="of-mini">(bytes)</tspan>:</text> <text class="of-t of-b of-dato" x="163" y="392" text-anchor="middle">100B</text> <text class="of-t of-b of-dato" x="317" y="392" text-anchor="middle">KB</text> <text class="of-t of-b of-dato" x="423" y="392" text-anchor="middle">MB</text> <text class="of-t of-b of-dato" x="536" y="392" text-anchor="middle">GB</text> <text class="of-t of-b of-dato" x="645" y="392" text-anchor="middle">TB</text> </svg></div><div class="of__nota"><p>La cátedra no la dibuja como pirámide: la dibuja como un <strong>embudo que se abre</strong> del procesador hacia la cinta, con la <strong>velocidad en ns</strong> y el <strong>tamaño en bytes</strong> de cada nivel en dos filas debajo. La pirámide de arriba sale de la fil. 8, donde el texto dice que la jerarquía «se puede pensar como una pirámide de múltiples capas»: es la misma idea con otra forma, y sirve para acordársela. Pero <strong>la figura que el profesor dio en clase es ésta</strong>, así que es la que conviene reconocer y poder reproducir en la hoja.</p></div><p class="fuentes">Redibujado de: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 11. No es la imagen de la filmina.</p></details></figure>
<!-- diagrama:fin jerarquia-memoria -->

### Dónde se sienta la caché: palabra contra bloque

<!-- diagrama:inicio cache-palabra-bloque -->
<figure class="dg" data-esquema="cache-palabra-bloque" aria-label="Diagrama: Dónde se sienta la caché: palabra contra bloque"><div class="dg__titulo"><p class="dg__mnemo">Tres cajas en fila. Hacia la CPU viaja UNA PALABRA; hacia la memoria principal, UN BLOQUE entero.</p></div><div class="dg__parte dg-bloques"><div class="dg__nodos"><div class="dg__n" data-rol="clave" data-eco="CPU" style="--i:0;--n:3;--h:205"><div class="dg__cab"><span class="dg__r">CPU</span></div><div class="dg__d"><p>Cuando necesita un dato, <strong>genera 1 dirección de memoria</strong>.</p></div></div><span class="dg__via">Word Transfer · 1 palabra</span><div class="dg__n" data-rol="neutro" data-eco="Caché" style="--i:1;--n:3;--h:185"><div class="dg__cab"><span class="dg__r">Caché</span><span class="dg__c">pequeña y muy rápida</span></div><div class="dg__d"><p><strong>Intercepta</strong> esa dirección y determina si tiene el dato. Puede estar en <strong>un chip separado, dentro de la CPU, o en ambos lugares</strong>. <strong>ACIERTO:</strong> se lo envía a la CPU <strong>a la velocidad de la caché</strong>.</p></div></div><span class="dg__via">Block Transfer · 1 bloque</span><div class="dg__n" data-rol="neutro" style="--i:2;--n:3;--h:265"><div class="dg__cab"><span class="dg__r">Memoria principal</span><span class="dg__c">grande y lenta</span></div><div class="dg__d"><p><strong>FALLO:</strong> se trae <strong>el bloque que contiene esa dirección</strong> —no sólo la palabra— y recién ahí la caché entrega el dato requerido a la CPU.</p></div></div></div></div><div class="dg__nota"><p><strong>Por qué un bloque y no una palabra sola</strong> Por el <strong>principio de localidad espacial</strong>: es altamente probable que los próximos elementos referenciados estén en las proximidades de los últimos referenciados. Traer sólo la palabra pedida desaprovecharía esa probabilidad.</p></div><p class="fuentes">Fuente: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 16, 19.</p><details class="of__caja"><summary><strong>Como lo dio la cátedra</strong> <span>la fil. 16: CPU · Cache · Main Memory</span></summary><div class="of__marco"><svg class="of of--angosta" viewBox="0 0 366 196" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="La caché se ubica entre la CPU y la memoria principal. Entre la CPU y la caché se transfiere una palabra por vez; entre la caché y la memoria principal, un bloque entero"> <defs><marker id="of-pta-pb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="of-pta2" d="M 0 0 L 10 5 L 0 10 z" /></marker></defs> <text class="of-t of-b" x="104" y="28" text-anchor="middle">Word Transfer</text> <text class="of-t of-mini" x="104" y="44" text-anchor="middle">1 palabra</text> <path class="of-llave" d="M 72 68 Q 72 58 80 58 L 98 58 Q 104 58 104 50 Q 104 58 110 58 L 128 58 Q 136 58 136 68" /> <text class="of-t of-b" x="247" y="28" text-anchor="middle">Block Transfer</text> <text class="of-t of-mini" x="247" y="44" text-anchor="middle">1 bloque</text> <path class="of-llave" d="M 216 68 Q 216 58 224 58 L 241 58 Q 247 58 247 50 Q 247 58 253 58 L 270 58 Q 278 58 278 68" /> <rect class="of-caja of-h-cpu" x="4" y="76" width="66" height="60" rx="4" /> <text class="of-t of-b of-rot" x="37" y="112" text-anchor="middle">CPU</text> <rect class="of-caja of-h-cac" x="138" y="76" width="76" height="60" rx="4" /> <text class="of-t of-b of-rot" x="176" y="112" text-anchor="middle">Cache</text> <text class="of-t of-mini" x="176" y="152" text-anchor="middle">caché</text> <rect class="of-caja of-h-mp" x="280" y="76" width="80" height="60" rx="4" /> <text class="of-t of-b" x="320" y="102" text-anchor="middle">Main</text> <text class="of-t of-b" x="320" y="120" text-anchor="middle">Memory</text> <text class="of-t of-mini" x="320" y="152" text-anchor="middle">memoria principal</text> <path class="of-fl2" d="M 74 98 L 134 98" marker-end="url(#of-pta-pb)" /> <path class="of-fl2" d="M 134 120 L 74 120" marker-end="url(#of-pta-pb)" /> <path class="of-fl2" d="M 218 98 L 276 98" marker-end="url(#of-pta-pb)" /> <path class="of-fl2" d="M 276 120 L 218 120" marker-end="url(#of-pta-pb)" /> <text class="of-t of-pie" x="4" y="184">La caché se ubica entre la memoria principal y la CPU.</text> </svg></div><div class="of__nota"><p>Es la primera figura del tema y la más fácil de reproducir en la hoja: <strong>tres cajas en fila y dos flechas con nombre distinto</strong>.</p><p>Los rótulos de la filmina están <strong>en inglés</strong> —<code>Word Transfer</code> y <code>Block Transfer</code>—; la traducción va debajo, en chico.</p><p>Lo único que hay que no olvidarse es <strong>la asimetría</strong>: la flecha de la izquierda mueve <strong>una palabra</strong> y la de la derecha mueve <strong>un bloque</strong>. De ahí sale todo lo demás del tema.</p></div><p class="fuentes">Redibujado de: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 16. No es la imagen de la filmina.</p></details></figure>
<!-- diagrama:fin cache-palabra-bloque -->

### Relación entre bloques y ranuras

<!-- diagrama:inicio cache-bloques-ranuras -->
<figure class="dg" data-esquema="cache-bloques-ranuras" aria-label="Diagrama: Relación entre bloques y ranuras"><div class="dg__titulo"><p class="dg__mnemo">Una línea de caché son DOS cosas: la etiqueta, que dice de dónde vino, y la ranura, que son k palabras. Todas las etiquetas juntas son el directorio.</p></div><div class="dg__parte dg-columnas"><div class="dg__nodos" style="--cols:2"><div class="dg__col dg__n" data-rol="clave" style="--h:2;--i:0"><div class="dg__cab" data-eco="Caché"><span class="dg__col-h">Caché</span><span class="dg__col-c">C líneas: 0, 1, 2 … C-1</span></div><div class="dg__sub"><div class="dg__n" data-rol="neutro" style="--i:0;--n:3;--h:2"><div class="dg__cab"><span class="dg__r">Etiqueta</span><span class="dg__c">una por línea</span></div><div class="dg__d"><p><strong>Identifica el bloque de la memoria que tiene copiado</strong> esa ranura.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:3;--h:2"><div class="dg__cab"><span class="dg__r">Bloque o ranura</span><span class="dg__c">k palabras</span></div><div class="dg__d"><p>La información se organiza en <strong>bloques (también llamados ranuras) de longitud fija</strong>: 8 bytes, 16 bytes, 32 bytes, etc.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:2;--n:3;--h:2"><div class="dg__cab"><span class="dg__r">DIRECTORIO</span><span class="dg__c">el conjunto de etiquetas</span></div><div class="dg__d"><p><strong>El conjunto de etiquetas forma el directorio de la caché.</strong> Es lo que la cátedra recuadra en rojo en la figura.</p></div></div></div></div><div class="dg__col dg__n" data-rol="neutro" style="--h:32;--i:1"><div class="dg__cab"><span class="dg__col-h">Memoria principal</span><span class="dg__col-c">direcciones 000 … 2ᴺ − 1</span></div><div class="dg__sub"><div class="dg__n" data-rol="neutro" data-eco="Palabra" style="--i:0;--n:3;--h:32"><div class="dg__cab"><span class="dg__r">Palabra</span><span class="dg__c">longitud de palabra</span></div><div class="dg__d"><p>La unidad direccionable: una celda de la columna de datos.</p></div></div><div class="dg__n" data-rol="neutro" data-eco="Bloque" style="--i:1;--n:3;--h:32"><div class="dg__cab"><span class="dg__r">Bloque</span><span class="dg__c">k palabras</span></div><div class="dg__d"><p>En los bloques de la caché <strong>se copian algunos bloques de idéntico tamaño</strong> de la memoria principal.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:2;--n:3;--h:32"><div class="dg__cab"><span class="dg__r">Cuántos entran</span></div><div class="dg__d"><p>La <strong>cantidad de bloques copiados</strong> depende del <strong>tamaño de la memoria caché</strong> y del <strong>tamaño del bloque</strong>.</p></div></div></div></div></div></div><div class="dg__nota"><p><strong>La misma <code>k</code> de los dos lados.</strong> Un bloque de la MP y una ranura de la caché miden lo mismo: por eso uno entra en la otra sin más. Lo que la caché agrega es <strong>la etiqueta</strong>, que la MP no necesita porque ahí la dirección ya dice dónde está cada cosa.</p></div><p class="fuentes">Fuente: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 17–18.</p><details class="of__caja"><summary><strong>Como lo dio la cátedra</strong> <span>la fil. 18: la caché a la izquierda, la MP a la derecha</span></summary><div class="of__marco"><svg class="of of--ancha" viewBox="0 0 740 486" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Relación entre bloques y ranuras: la caché tiene C líneas, cada una con una etiqueta y un bloque o ranura de k palabras; el conjunto de etiquetas es el directorio. La memoria principal tiene 2 elevado a N palabras agrupadas en bloques de k palabras, y un bloque de la memoria principal se copia en una ranura de la caché"> <defs> <marker id="of-pta-br" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="of-pta2" d="M 0 0 L 10 5 L 0 10 z" /></marker> <marker id="of-ptr-br" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path class="of-pta" d="M 0 0 L 10 5 L 0 10 z" /></marker> </defs> <text class="of-t of-b of-rot" x="14" y="24">Relación entre bloques y ranuras</text> <text class="of-t of-b of-chico" x="14" y="58">Número</text> <text class="of-t of-b of-chico" x="14" y="74">de línea</text> <path class="of-marca" d="M 56 82 L 82 112" marker-end="url(#of-ptr-br)" /> <text class="of-t of-b of-chico" x="129" y="106" text-anchor="middle">Etiquetas</text> <text class="of-t of-b of-chico" x="302" y="106" text-anchor="middle">Bloque o ranura</text> <rect class="of-caja of-h-cac" x="96" y="116" width="66" height="24" rx="2" /> <rect class="of-caja of-h-mp"  x="162" y="116" width="280" height="24" rx="2" /> <text class="of-t of-num" x="88" y="133" text-anchor="end">0</text> <rect class="of-caja of-h-cac" x="96" y="142" width="66" height="24" rx="2" /> <rect class="of-cel" x="162" y="142" width="280" height="24" rx="2" /> <text class="of-t of-num" x="88" y="159" text-anchor="end">1</text> <rect class="of-caja of-h-cac" x="96" y="168" width="66" height="24" rx="2" /> <rect class="of-cel" x="162" y="168" width="280" height="24" rx="2" /> <text class="of-t of-num" x="88" y="185" text-anchor="end">2</text> <text class="of-t of-num" x="302" y="216" text-anchor="middle">·</text> <text class="of-t of-num" x="302" y="234" text-anchor="middle">·</text> <text class="of-t of-num" x="302" y="252" text-anchor="middle">·</text> <rect class="of-caja of-h-cac" x="96" y="268" width="66" height="24" rx="2" /> <rect class="of-cel" x="162" y="268" width="280" height="24" rx="2" /> <text class="of-t of-num" x="88" y="285" text-anchor="end">C-1</text> <rect class="of-resalta" x="92" y="112" width="74" height="184" rx="3" fill="none" /> <text class="of-t of-b of-chico" x="129" y="318" text-anchor="middle">DIRECTORIO</text> <path class="of-fl2" d="M 170 344 L 434 344" marker-start="url(#of-pta-br)" marker-end="url(#of-pta-br)" /> <text class="of-t of-b of-chico" x="302" y="370" text-anchor="middle">Longitud de bloque</text> <text class="of-t of-b of-chico" x="302" y="386" text-anchor="middle">(k palabras)</text> <text class="of-t of-b of-chico" x="548" y="42" text-anchor="end">Dirección</text> <text class="of-t of-b of-chico" x="548" y="58" text-anchor="end">de memoria</text> <text class="of-t of-b of-chico" x="598" y="58" text-anchor="middle">Datos</text> <rect class="of-caja of-h-mp" x="556" y="70" width="84" height="18" rx="1" /> <text class="of-t of-num" x="548" y="84" text-anchor="end">000</text> <rect class="of-caja of-h-mp" x="556" y="88" width="84" height="18" rx="1" /> <text class="of-t of-num" x="548" y="102" text-anchor="end">001</text> <rect class="of-caja of-h-mp" x="556" y="106" width="84" height="18" rx="1" /> <text class="of-t of-num" x="548" y="120" text-anchor="end">002</text> <rect class="of-caja of-h-mp" x="556" y="124" width="84" height="18" rx="1" /> <text class="of-t of-num" x="548" y="138" text-anchor="end">003</text> <rect class="of-cel" x="556" y="142" width="84" height="222" rx="1" /> <text class="of-t of-num" x="598" y="212" text-anchor="middle">·</text> <text class="of-t of-num" x="598" y="240" text-anchor="middle">·</text> <text class="of-t of-num" x="598" y="268" text-anchor="middle">·</text> <rect class="of-cel" x="556" y="364" width="84" height="18" rx="1" /> <rect class="of-cel" x="556" y="382" width="84" height="18" rx="1" /> <rect class="of-cel" x="556" y="400" width="84" height="18" rx="1" /> <rect class="of-cel" x="556" y="418" width="84" height="18" rx="1" /> <text class="of-t of-num" x="548" y="432" text-anchor="end">2<tspan dy="-5" font-size="10">N</tspan><tspan dy="5"> - 1</tspan></text> <path class="of-llave" d="M 648 70 L 656 70 L 656 100 L 664 106 L 656 112 L 656 142 L 648 142" /> <text class="of-t of-b of-chico" x="696" y="102" text-anchor="middle">Bloque</text> <text class="of-t of-b of-chico" x="696" y="118" text-anchor="middle">(k palabras)</text> <ellipse class="of-marca" cx="696" cy="108" rx="42" ry="24" /> <path class="of-llave" d="M 648 364 L 656 364 L 656 394 L 664 400 L 656 406 L 656 436 L 648 436" /> <text class="of-t of-b of-chico" x="672" y="405" text-anchor="start">Bloque</text> <path class="of-fl2" d="M 562 456 L 634 456" marker-start="url(#of-pta-br)" marker-end="url(#of-pta-br)" /> <text class="of-t of-b of-chico" x="598" y="478" text-anchor="middle">Longitud de palabra</text> <path class="of-marca" d="M 552 106 L 448 128" marker-end="url(#of-ptr-br)" /> </svg></div><div class="of__nota"><p>La figura pone <strong>la caché a la izquierda y la memoria principal a la derecha</strong>, y lo que las une es <strong>una sola flecha</strong>: el bloque <code>000–003</code> de la MP copiado en la ranura de la línea 0.</p><p>Las tres medidas que la figura nombra y que conviene saber señalar son <strong>longitud de palabra</strong> (el ancho de una celda de la MP), <strong>longitud de bloque</strong> = <strong>k palabras</strong> (el ancho de una ranura) y el rango de direcciones de la MP, de <code>000</code> a <strong>2ᴺ − 1</strong>.</p><p><strong>Lo rojo es de la cátedra, no del sitio:</strong> el recuadro sobre la columna de etiquetas —que es el <strong>DIRECTORIO</strong>—, la flecha que señala el <strong>número de línea</strong>, la flecha del bloque de la MP a la ranura, y el óvalo sobre <strong>«Bloque (k palabras)»</strong>.</p></div><p class="fuentes">Redibujado de: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 18. No es la imagen de la filmina.</p></details></figure>
<!-- diagrama:fin cache-bloques-ranuras -->

### Las 3 correspondencias de caché

Ésta es **la pregunta más tomada del tema** y el dibujo que peor sale de
memoria. Mirala animada antes de ver el esquema estático: son los mismos datos
de la filmina —MP de 2 GB, bloques de 1 KB, caché de 4 bloques— pero viendo a
dónde va a parar el bloque en cada política.

<motor-leccion escena="cache-correspondencias" paso-a-paso></motor-leccion>

!!! tip "Cómo usarla"
    El botón **⏭** avanza de a un paso, y la barra espaciadora reproduce y
    pausa. Frena sola para preguntarte dos cosas: contestalas antes de seguir,
    que es donde se fija.

<!-- diagrama:inicio correspondencias-cache -->
<figure class="dg" data-esquema="correspondencias-cache" aria-label="Diagrama: Las 3 correspondencias de caché"><div class="dg__titulo"><p class="dg__mnemo">Libertad total, lugar fijo, o un conjunto de lugares. Cuanta más libertad, más caro el directorio.</p></div><div class="dg__parte dg-columnas"><p class="dg__pt">Ejemplo de la teoría: MP de 16 MB (24 bits), caché de 64 KB, bloques de 4 bytes</p><div class="dg__nodos" style="--cols:3"><div class="dg__col dg__n" data-rol="neutro" style="--h:2;--i:0"><div class="dg__cab"><span class="dg__col-h">Totalmente asociativa</span><span class="dg__col-c">libremente en cualquier lugar</span></div><div class="dg__sub"><div class="dg__n" data-rol="clave" style="--i:0;--n:4;--h:2"><div class="dg__cab"><span class="dg__r">2 campos</span><span class="dg__c">Tag 22 · Word 2</span></div><div class="dg__d"><p>La dirección se parte en <strong>Tag</strong> (el bloque, 22 bits) y <strong>Word</strong> (2 bits).</p></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:4;--h:2"><div class="dg__cab"><span class="dg__r">Organización</span><span class="dg__c">16 K líneas de 4 bytes</span></div></div><div class="dg__n" data-rol="neutro" style="--i:2;--n:4;--h:2"><div class="dg__cab"><span class="dg__r">Comparación</span></div><div class="dg__d"><p>El tag se compara <strong>simultáneamente con TODAS las etiquetas</strong> del directorio. Requiere <strong>memoria asociativa (CAM)</strong>.</p></div></div><div class="dg__n" data-rol="aviso" data-eco="Balance" style="--i:3;--n:4;--h:32"><div class="dg__cab"><span class="dg__r">Balance</span></div><div class="dg__d"><p>✔ Libertad absoluta de asignación y reemplazo. ✘ Directorio <strong>complejo y costoso</strong>.</p></div></div></div></div><div class="dg__col dg__n" data-rol="neutro" style="--h:32;--i:1"><div class="dg__cab" data-eco="Directa"><span class="dg__col-h">Directa</span><span class="dg__col-c">sólo en un lugar fijo</span></div><div class="dg__sub"><div class="dg__n" data-rol="clave" style="--i:0;--n:4;--h:32"><div class="dg__cab"><span class="dg__r">3 campos</span><span class="dg__c">Tag 8 · Line 14 · Word 2</span></div><div class="dg__d"><p>La dirección se parte en <strong>Tag</strong> (el grupo, 8 bits), <strong>Line</strong> (14) y <strong>Word</strong> (2).</p></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:4;--h:32"><div class="dg__cab"><span class="dg__r">Organización</span><span class="dg__c">256 grupos de 16.384 bloques</span></div><div class="dg__d"><p>MP: 256 grupos de 16.384 bloques. Caché: <strong>16 K líneas</strong> de 4 bytes por línea.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:2;--n:4;--h:32"><div class="dg__cab"><span class="dg__r">Comparación</span></div><div class="dg__d"><p>N.º de línea de caché = <strong>n.º de bloque referenciado MOD n.º de líneas de la caché</strong>. El tag se compara con <strong>UNA sola etiqueta</strong>: la de la línea que le corresponde.</p></div></div><div class="dg__n" data-rol="aviso" data-eco="Balance" style="--i:3;--n:4;--h:32"><div class="dg__cab"><span class="dg__r">Balance</span></div><div class="dg__d"><p>✔ <strong>Muy simple</strong> de implementar y poco costosa. ✘ Dos bloques que caen en la <strong>misma línea</strong>, accedidos repetidamente, dan <strong>muchos desaciertos</strong>.</p></div></div></div></div><div class="dg__col dg__n" data-rol="ok" style="--h:145;--i:2"><div class="dg__cab"><span class="dg__col-h">Asociativa por conjuntos</span><span class="dg__col-c">un conjunto restringido de lugares</span></div><div class="dg__sub"><div class="dg__n" data-rol="clave" style="--i:0;--n:4;--h:145"><div class="dg__cab"><span class="dg__r">3 campos</span><span class="dg__c">Tag 9 · Conjunto 13 · Palabra 2</span></div><div class="dg__d"><p>La dirección se parte en <strong>Tag</strong> (el grupo, 9 bits), <strong>Conjunto</strong> (13) y <strong>Palabra</strong> (2).</p></div></div><div class="dg__n" data-rol="neutro" style="--i:1;--n:4;--h:145"><div class="dg__cab"><span class="dg__r">Organización</span><span class="dg__c">N vías: 2, 4, 8…</span></div><div class="dg__d"><p>La caché de 64 KB se divide en <strong>N conjuntos (N vías)</strong>. En el ejemplo: <strong>2 conjuntos de 8 K líneas</strong> cada uno.</p></div></div><div class="dg__n" data-rol="neutro" style="--i:2;--n:4;--h:145"><div class="dg__cab"><span class="dg__r">Comparación</span></div><div class="dg__d"><p>El tag se compara con las etiquetas <strong>del conjunto</strong> que le corresponde.</p></div></div><div class="dg__n" data-rol="ok" data-eco="Balance" style="--i:3;--n:4;--h:145"><div class="dg__cab"><span class="dg__r">Balance</span></div><div class="dg__d"><p>✔ <strong>Combina lo mejor de las otras dos</strong> correspondencias.</p></div></div></div></div></div></div><div class="dg__nota"><p><strong>Reemplazo:</strong> en la <strong>directa no hay elección</strong>, porque la asignación es fija. En las otras dos se elige con <strong>LRU, FIFO, LFU o aleatorio</strong>.</p></div><p class="fuentes">Fuente: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 42–55.</p><details class="of__caja"><summary><strong>Como lo dio la cátedra</strong> <span>la fil. 43: dónde puede ir el bloque 5</span></summary><div class="of__marco"><svg class="of" viewBox="0 0 560 700" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Dónde puede ir el bloque 5 de la memoria principal en cada política de asignación: una sola línea en la directa, cualquiera de las cuatro en la asociativa, cualquiera de las dos del conjunto 1 en la asociativa de 2 vías"> <defs> <marker id="of-pta-corr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"> <path class="of-pta" d="M 0 0 L 10 5 L 0 10 z" /> </marker> </defs> <text class="of-t of-b of-rot" x="24" y="36">Memoria</text> <text class="of-t of-b of-rot" x="24" y="54">Principal</text> <rect class="of-caja of-h-mp" x="24" y="70" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="99" text-anchor="end">0</text> <rect class="of-caja of-h-mp" x="24" y="120" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="149" text-anchor="end">1</text> <rect class="of-caja of-h-mp" x="24" y="170" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="199" text-anchor="end">2</text> <rect class="of-caja of-h-mp" x="24" y="220" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="249" text-anchor="end">3</text> <rect class="of-caja of-h-mp" x="24" y="270" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="299" text-anchor="end">4</text> <rect class="of-caja of-h-mp of-mp--5" x="24" y="320" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="349" text-anchor="end">5</text> <rect class="of-caja of-h-mp" x="24" y="370" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="399" text-anchor="end">6</text> <rect class="of-caja of-h-mp" x="24" y="420" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="449" text-anchor="end">7</text> <rect class="of-caja of-h-mp" x="24" y="470" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="499" text-anchor="end">8</text> <rect class="of-caja of-h-mp" x="24" y="520" width="126" height="46" rx="3" /> <text class="of-t of-b" x="138" y="549" text-anchor="end">…</text> <text class="of-t of-b of-rot" x="300" y="52">Directa</text> <rect class="of-caja of-h-cac" x="300" y="62" width="170" height="132" rx="4" /> <rect class="of-caja of-h-cac of-cab" x="300" y="62" width="170" height="30" rx="4" /> <text class="of-t of-b" x="385" y="83" text-anchor="middle">Caché</text> <rect class="of-caja of-linea" x="312" y="98" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="114">0</text> <rect class="of-caja of-linea of-li--ok" x="312" y="122" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="138">1</text> <rect class="of-caja of-linea" x="312" y="146" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="162">2</text> <rect class="of-caja of-linea" x="312" y="170" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="186">3</text> <text class="of-t of-pie" x="300" y="218">Bloque 5 mod 4 líneas = 1</text> <text class="of-t of-b of-rot" x="300" y="264">Asociativa</text> <rect class="of-caja of-h-cac" x="300" y="274" width="170" height="132" rx="4" /> <rect class="of-caja of-h-cac of-cab" x="300" y="274" width="170" height="30" rx="4" /> <text class="of-t of-b" x="385" y="295" text-anchor="middle">Caché</text> <rect class="of-caja of-linea of-li--ok" x="312" y="310" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="326">0</text> <rect class="of-caja of-linea of-li--ok" x="312" y="334" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="350">1</text> <rect class="of-caja of-linea of-li--ok" x="312" y="358" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="374">2</text> <rect class="of-caja of-linea of-li--ok" x="312" y="382" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="398">3</text> <text class="of-t of-pie" x="300" y="430">Puede ir a cualquier línea</text> <text class="of-t of-b of-rot" x="300" y="476">Asociativa 2 vías</text> <rect class="of-caja of-h-cac" x="300" y="486" width="170" height="132" rx="4" /> <rect class="of-caja of-h-cac of-cab" x="300" y="486" width="170" height="30" rx="4" /> <text class="of-t of-b" x="385" y="507" text-anchor="middle">Caché</text> <rect class="of-caja of-linea" x="312" y="522" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="538">0</text> <rect class="of-caja of-linea" x="312" y="546" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="562">1</text> <rect class="of-caja of-linea of-li--ok" x="312" y="570" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="586">2</text> <rect class="of-caja of-linea of-li--ok" x="312" y="594" width="146" height="22" rx="2" /> <text class="of-t of-num" x="476" y="610">3</text> <path class="of-llave" d="M 492 522 L 498 522 L 498 568 L 492 568" /> <text class="of-t of-b of-num" x="504" y="550.0">0</text> <path class="of-llave" d="M 492 570 L 498 570 L 498 616 L 492 616" /> <text class="of-t of-b of-num" x="504" y="598.0">1</text> <text class="of-t of-pie" x="300" y="642">Bloque 5 mod 2 conjuntos = 1</text> <path class="of-fl" d="M 152 343 C 215 343 235 133 296 133" marker-end="url(#of-pta-corr)" /> <path class="of-fl" d="M 152 343 C 215 343 235 321 296 321" marker-end="url(#of-pta-corr)" /> <path class="of-fl" d="M 152 343 C 215 343 235 345 296 345" marker-end="url(#of-pta-corr)" /> <path class="of-fl" d="M 152 343 C 215 343 235 369 296 369" marker-end="url(#of-pta-corr)" /> <path class="of-fl" d="M 152 343 C 215 343 235 393 296 393" marker-end="url(#of-pta-corr)" /> <path class="of-fl" d="M 152 343 C 215 343 235 581 296 581" marker-end="url(#of-pta-corr)" /> <path class="of-fl" d="M 152 343 C 215 343 235 605 296 605" marker-end="url(#of-pta-corr)" /> </svg></div><div class="of__nota"><p>La filmina no compara los tres campos de la dirección: muestra <strong>un solo bloque, el 5, y adónde llega la flecha</strong> en cada política. Eso es lo que hay que poder dibujar de memoria.</p><p><strong>Directa</strong>: una sola flecha, a la línea 1. <code>Bloque 5 mod 4 líneas = 1</code>.</p><p><strong>Asociativa</strong>: cuatro flechas, una a cada línea.</p><p><strong>Asociativa de 2 vías</strong>: dos flechas, a las dos líneas del conjunto 1. <code>Bloque 5 mod 2 conjuntos = 1</code>.</p><p>Las fil. 45, 49 y 53 agregan, una por política, el <strong>esquema de operación completo</strong> (dirección partida en campos, directorio, comparación, acierto y fallo). Ésos son figuras de Stallings reproducidas en la filmina: están desarrolladas en texto más arriba en esta misma ficha.</p></div><p class="fuentes">Redibujado de: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 43. No es la imagen de la filmina.</p></details></figure>
<!-- diagrama:fin correspondencias-cache -->

<p class="fuentes">Fuente: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 8–15 (jerarquía) y fil. 42–55 (correspondencias). La animación usa el ejemplo numérico de la fil. 42–55, sin agregar datos.</p>

## Ventajas y desventajas o comparaciones

### Comparación de las 3 correspondencias

| | **Directa** | **Totalmente asociativa** | **Asociativa por conjuntos** |
|---|---|---|---|
| **Dónde puede ir un bloque de MP** | En **una única línea fija** | En **cualquier línea** | En alguna línea de **un conjunto determinado** |
| **Campos de la dirección** | Tag (grupo) + Line + Word | Tag (bloque) + Word | Tag (grupo) + Conjunto + Palabra |
| **Comparación de etiquetas** | Contra **una sola** etiqueta, la de la línea correspondiente | Contra **todas** las etiquetas, simultáneamente | Contra las etiquetas **del conjunto** |
| **Hardware del directorio** | Simple | **Complejo y costoso**: requiere memoria asociativa (CAM) | Intermedio |
| **Costo de implementación** | **Poco costosa** | **Costosa** | Intermedio |
| **Reemplazo** | **No hay elección**: reemplaza indefectiblemente el bloque de esa ranura | **Libertad absoluta** de asignación y reemplazo | Elección **dentro del conjunto**: LRU, FIFO, LFU o aleatorio |
| **Rendimiento** | **Aceptable, a veces malo**: dos bloques que caen en la misma línea, accedidos repetidamente, generan muchísimos desaciertos | Mejor aprovechamiento del espacio de la caché | **Combina lo mejor de las otras dos** |

### Cómo impacta el tamaño del bloque

Aumentar el tamaño del bloque **mejora la tasa de aciertos** —aprovecha la
localidad espacial— **hasta cierto punto**; pasado ese punto ya no mejora. Y tiene
dos efectos contrarios: **hay menos bloques de la MP en la caché**, lo que tiende
a **aumentar la tasa de fallos**, y **aumenta la penalización por fallo** porque
son más palabras a transferir. **Existe un valor óptimo.**

### Write-through vs. write-back

Ver la tabla en [Políticas de escritura](#politicas-de-escritura). En síntesis:
write-through mantiene la MP siempre coherente al precio de **más tráfico de
bus**; write-back reduce el tráfico al precio de que **la MP puede estar
desactualizada** hasta el reemplazo del bloque.

<p class="fuentes">Fuente: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 29, 42, 47, 51, 54, 57–58, 63.</p>

## Ejemplo del curso

### Análisis cuantitativo del impacto de los fallos

**Enunciado.** Se tiene un procesador con **frecuencia de reloj de 2 GHz**,
**CPI = 1** (ciclos de reloj por instrucción) y **cachés de instrucciones y datos
separadas**. ¿Cuánto tarda en ejecutar **100 instrucciones**?

Si f = 2 GHz, el período del reloj es:

> T = 1/f = 1 / (2 × 10⁹) s = 0,5 × 10⁻⁹ s = **0,5 ns**
> Es decir: **1 instrucción = 1 ciclo de reloj = 0,5 ns**

**Fórmulas generales:**

> t<sub>total</sub> = t<sub>cpu</sub> + t<sub>mem_inst</sub> + t<sub>mem_datos</sub>
>
> t<sub>mem_inst</sub> = N.º accesos<sub>Ins</sub> × (t<sub>accesoCI</sub> + TF<sub>CI</sub> · PF<sub>MI</sub>)
>
> t<sub>mem_datos</sub> = N.º accesos<sub>Dat</sub> × (t<sub>accesoCD</sub> + TF<sub>CD</sub> · PF<sub>MD</sub>)

donde **t<sub>cpu</sub>** es el tiempo de ejecución de la instrucción,
**t<sub>mem</sub>** el tiempo de acceso a instrucciones y datos, y
**PF<sub>MI</sub>** / **PF<sub>MD</sub>** las penalizaciones por falla de acceso a
las cachés de instrucciones y de datos.

#### Caso 1 — cachés ideales

Dos cachés ideales, **CI** (instrucciones) y **CD** (datos):

- t<sub>accesoCI</sub> = t<sub>accesoCD</sub> = **0**
- TF<sub>CI</sub> = TF<sub>CD</sub> = **0** (la CPU siempre acierta)

Entonces t<sub>mem</sub> = 0, y por lo tanto:

> **t<sub>total</sub> = t<sub>cpu</sub> = nI × CPI × T = 100 × 1 × 0,5 ns = 50 ns**

El tiempo total gastado en ejecutar 100 instrucciones corresponde **únicamente al
tiempo neto ocupado por la CPU**, dado que no hay pérdidas de tiempo por accesos a
las cachés.

#### Caso 2 — tasas de fallo realistas

Ahora los tiempos de acceso siguen siendo despreciables (0), pero las tasas de
falla son más "reales":

| | **Caché de instrucciones (CI)** | **Caché de datos (CD)** |
|---|---|---|
| t<sub>acceso</sub> | 0 | 0 |
| **TF** | **4 %** (0,04) | **6 %** (0,06) |
| **PF** | **100 ns** | **115 ns** |

Se supone además que **el 25 % de las instrucciones acceden a datos**.

> t<sub>mem_inst</sub> = 100 × (0 + 0,04 × 100 ns) = **400 ns**
> t<sub>mem_datos</sub> = 25 × (0 + 0,06 × 115 ns) = **172,5 ns**
> **t<sub>total</sub> = 50 ns + 400 ns + 172,5 ns = 622,5 ns**

#### Conclusiones del análisis

En el análisis se consideró que las tasas de fallo de instrucciones y datos son
**típicas**, y que los tiempos de acceso a las cachés **se desprecian** respecto de
las penalizaciones por fallo.

**Las penalizaciones por fallo en los accesos a las cachés de instrucciones y
datos producen un tiempo de ejecución más de 10 veces superior al requerido por la
CPU.** Es decir: **el tiempo gastado por accesos a la memoria principal —en el caso
de fallos— es mucho mayor que el propio de la CPU.**

### Comparación de las 3 políticas de asignación con los mismos datos

La teoría compara los resultados de implementar las 3 políticas sobre un mismo
sistema:

- **MP de 2 GB** (31 bits)
- **Bloques de 1 KB** (10 bits)
- **MC de 4 KB**, de **4 bloques**

| Política | Reparto de bits |
|---|---|
| **Directa** | 2 bits para n.º de bloque/grupo + **19 bits** n.º de grupo |
| **Asociativa** | **21 bits** n.º de bloque |
| **Asociativa de 2 conjuntos** | 1 bit n.º de bloque/grupo + **20 bits** n.º de grupo |

Los otros ejemplos numéricos de las filminas usan una **memoria de 16 MB y caché
de 64 KB con bloques de 4 bytes** (24 bits de dirección):

| Política | Reparto de los 24 bits | Organización de la caché |
|---|---|---|
| **Totalmente asociativa** | 22 bits bloque + 2 bits palabra | 16 K líneas (16.384) de 4 bytes/línea |
| **Directa** | 8 bits grupo + 14 bits bloque + 2 bits palabra | 16 K líneas de 4 bytes; MP = 256 grupos de 16.384 bloques |
| **Asociativa por conjuntos de 2 vías** | 9 bits grupo + 13 bits conjunto + 2 bits palabra | 2 conjuntos de 8 K líneas cada uno |

### Cachés reales

=== "Pentium 4"

    - **2 niveles de caché: L1 y L2**, ambas **integradas en el chip** del
      procesador.
    - Ancho de banda de las transferencias: **48 GBytes/s**.
    - La arquitectura admite un **tercer nivel (L3)** en el mismo chip, para
      aplicaciones en servidores.

    **Caché L1** — integrada por 2 cachés, una de datos y otra de instrucciones:

    | Caché de datos | Caché de instrucciones |
    |---|---|
    | Tamaño: **8 KB** | Tamaño: **12 KB** |
    | **128 bloques de 64 bytes** | Almacena **segmentos de caminos de ejecución de instrucciones decodificadas (trazas)** |
    | Organización: **asociativa por conjuntos de 4 vías** | — |
    | Política de escritura: **write-through** (inmediata) | — |
    | Velocidad: acceso a los datos enteros en **2 ciclos de reloj** | — |

    **Caché L2** (interna), **unificada** para datos e instrucciones:

    - Capacidad: **256 KBytes**
    - Bloques de **128 bytes**
    - Función de mapeo: **asociativa por conjuntos de 8 vías**
    - Política de escritura: **post-escritura** (write-back)
    - Latencia de acceso: **7 ciclos de reloj**

=== "PowerPC G3"

    - También tiene **2 niveles de caché: L1 y L2 (1 MB)**.
    - La **L1 dividida** en caché de instrucciones (**32 KB**) y de datos
      (**32 KB**).

<p class="fuentes">Fuente: <code>Teorías/07 Arq clase7 Memoria.pdf</code>, fil. 33–40, 44, 48, 52, 55, 65–69.</p>

## Repaso de este tema

Terminaste de leer. Ahora **producí**, que es lo que se evalúa:

<ul class="pract-repaso">
  <li><a href="../../practica/conceptos/?tema=memoria-cache">Armá la respuesta de Memoria caché</a></li>
  <li><a href="../../practica/quiz/?tema=memoria-cache">Quiz conceptual</a></li>
  <li><a href="../../practica/juego/?tema=memoria-cache">Contrarreloj sólo de este tema</a></li>
  <li><a href="../../practica/fichas/?tema=memoria-cache">Fichas de recuperación activa</a></li>
</ul>

## Preguntas de final sobre este tema

[:material-help-box: Ver el banco de preguntas de memoria caché](../finales/temas/memoria-cache.md)

!!! tip "Es el tema más tomado"
    Con **38 apariciones** relevadas, memoria caché encabeza la
    [tabla de frecuencia](../finales/frecuencia.md).

## Fuentes citadas

- `Teorías/07 Arq clase7 Memoria.pdf` — 70 filminas. Fuente primaria del tema.

**Referencias que da la propia cátedra** (fil. 70): *Organización y Arquitectura de
Computadoras*, William Stallings, capítulo 4, 5.ª ed.; *Diseño y evaluación de
arquitecturas de computadoras*, M. Beltrán y A. Guzmán, capítulo 2, apartados 2.1
a 2.4, 1.ª ed.

<!-- stallings:inicio memoria-cache -->
<details class="st__det"><summary><strong>Dónde leer esto en Stallings</strong> <span>(1 capítulo)</span></summary><section class="st" data-tema="memoria-cache"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 4</span><span class="st__ct">Memoria caché</span><span class="st__cp">pp. 103–148</span></p><ul class="st__secs"><li><span class="st__num">4.1</span><span class="st__t">Conceptos básicos sobre sistemas de memoria de computadores</span><span class="st__p">p.&nbsp;103</span></li><li><span class="st__num">4.2</span><span class="st__t">Principios básicos de las memorias caché</span><span class="st__p">p.&nbsp;111</span></li><li><span class="st__num">4.3</span><span class="st__t">Elementos de diseño de la caché</span><span class="st__p">p.&nbsp;114</span></li><li><span class="st__num">4.4</span><span class="st__t">Organización de la caché en el Pentium 4 y el PowerPC</span><span class="st__p">p.&nbsp;139</span></li></ul><p class="st__nota"><strong>4.3 es el corazón del tema</strong>: ahí están las tres correspondencias, los algoritmos de sustitución y las políticas de escritura, que es exactamente lo que pregunta el final. La jerarquía de memoria completa es 4.1.</p></div></section></details>
<!-- stallings:fin memoria-cache -->
