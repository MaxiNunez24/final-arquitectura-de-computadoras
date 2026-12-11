# Qué leer de Stallings

*Organización y arquitectura de computadores*, **7.ª edición, Pearson**.
Es el **texto base declarado por la cátedra**: es donde se defiende una
respuesta. Son 800 páginas, así que acá está **qué leer para cada tema**
y en qué orden, con la página impresa.

!!! warning "Esto NO reemplaza a las filminas"
    Las 11 fichas están escritas **desde las teorías de cátedra**, que
    es lo que se dio en clase y lo que el final evalúa. Stallings entra
    donde las filminas nombran algo y no lo desarrollan, y en esos
    casos la ficha lo dice. Este mapa es para **leer el libro en orden
    útil**, no para reemplazar lo otro.

!!! tip "Las páginas son las IMPRESAS, no las del PDF"
    El desfase es de **22**: la página impresa 80 es la 102 del PDF.

## Memoria caché

<section class="st" data-tema="memoria-cache"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 4</span><span class="st__ct">Memoria caché</span><span class="st__cp">pp. 103–148</span></p><ul class="st__secs"><li><span class="st__num">4.1</span><span class="st__t">Conceptos básicos sobre sistemas de memoria de computadores</span><span class="st__p">p.&nbsp;103</span></li><li><span class="st__num">4.2</span><span class="st__t">Principios básicos de las memorias caché</span><span class="st__p">p.&nbsp;111</span></li><li><span class="st__num">4.3</span><span class="st__t">Elementos de diseño de la caché</span><span class="st__p">p.&nbsp;114</span></li><li><span class="st__num">4.4</span><span class="st__t">Organización de la caché en el Pentium 4 y el PowerPC</span><span class="st__p">p.&nbsp;139</span></li></ul><p class="st__nota"><strong>4.3 es el corazón del tema</strong>: ahí están las tres correspondencias, los algoritmos de sustitución y las políticas de escritura, que es exactamente lo que pregunta el final. La jerarquía de memoria completa es 4.1.</p></div></section>

[Ir a la ficha](temas/memoria-cache.md)

## Entrada/Salida

<section class="st" data-tema="entrada-salida"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 7</span><span class="st__ct">Entrada/salida</span><span class="st__cp">pp. 207–252</span></p><ul class="st__secs"><li><span class="st__num">7.1</span><span class="st__t">Dispositivos externos</span><span class="st__p">p.&nbsp;209</span></li><li><span class="st__num">7.2</span><span class="st__t">Módulos de E/S</span><span class="st__p">p.&nbsp;210</span></li><li><span class="st__num">7.3</span><span class="st__t">E/S programada</span><span class="st__p">p.&nbsp;217</span></li><li><span class="st__num">7.4</span><span class="st__t">E/S mediante interrupciones</span><span class="st__p">p.&nbsp;221</span></li><li><span class="st__num">7.6</span><span class="st__t">Canales y procesadores de E/S</span><span class="st__p">p.&nbsp;235</span></li><li><span class="st__num">7.7</span><span class="st__t">La interfaz externa: FireWire e InfiniBand</span><span class="st__p">p.&nbsp;237</span></li></ul><p class="st__nota">Las <strong>tres técnicas de gestión</strong> son 7.3, 7.4 y 7.5 en ese orden, y el libro las compara igual que la clase 3. La estructura interna del módulo de E/S es 7.2.</p></div></section>

[Ir a la ficha](temas/entrada-salida.md)

## DMA — Acceso Directo a Memoria

<section class="st" data-tema="dma"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 7</span><span class="st__ct">Entrada/salida</span><span class="st__cp">pp. 207–252</span></p><ul class="st__secs"><li><span class="st__num">7.5</span><span class="st__t">Acceso directo a memoria</span><span class="st__p">p.&nbsp;229</span></li><li><span class="st__num">7.6</span><span class="st__t">Canales y procesadores de E/S</span><span class="st__p">p.&nbsp;235</span></li></ul><p class="st__nota">7.5 trae el robo de ciclo y las tres configuraciones del DMAC (bus único, bus único con DMAC integrado, bus de E/S).</p></div><p class="st__ojo">El <strong>ejemplo numérico de DMA</strong> que falta en las fichas está en el libro como los problemas <strong>7.12 y 7.13 (pp. 270–273)</strong>, pero <strong>sin resolución</strong>. Sirven como ejercicio, no como ejemplo resuelto.</p></section>

[Ir a la ficha](temas/dma.md)

## Interrupciones

<section class="st" data-tema="interrupciones"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 3</span><span class="st__ct">Perspectiva de alto nivel del funcionamiento y de las interconexiones</span><span class="st__cp">pp. 57–102</span></p><ul class="st__secs"><li><span class="st__num">3.2</span><span class="st__t">Funcionamiento del computador</span><span class="st__p">p.&nbsp;61</span></li></ul><p class="st__nota">Acá está el <strong>ciclo de instrucción con la fase de interrupción</strong>, el tratamiento de interrupciones múltiples (secuencial y anidado) y qué se salva en la pila. Es la contraparte de la clase 2.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 7</span><span class="st__ct">Entrada/salida</span><span class="st__cp">pp. 207–252</span></p><ul class="st__secs"><li><span class="st__num">7.4</span><span class="st__t">E/S mediante interrupciones</span><span class="st__p">p.&nbsp;221</span></li></ul><p class="st__nota">El <strong>tratamiento de la interrupción desde el lado del hardware</strong>: líneas múltiples, consulta software (polling), encadenamiento (daisy chain) y arbitraje por bus.</p></div></section>

[Ir a la ficha](temas/interrupciones.md)

## Buses

<section class="st" data-tema="buses"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 3</span><span class="st__ct">Perspectiva de alto nivel del funcionamiento y de las interconexiones</span><span class="st__cp">pp. 57–102</span></p><ul class="st__secs"><li><span class="st__num">3.3</span><span class="st__t">Estructuras de interconexión</span><span class="st__p">p.&nbsp;75</span></li><li><span class="st__num">3.4</span><span class="st__t">Interconexión con buses</span><span class="st__p">p.&nbsp;77</span></li><li><span class="st__num">3.5</span><span class="st__t">PCI</span><span class="st__p">p.&nbsp;87</span></li></ul><p class="st__nota"><strong>La temporización asíncrona, que las filminas dan sólo como cronograma, está desarrollada acá: pp. 105–107</strong>, con las figuras 3.19 y 3.20. Los elementos de diseño del bus (anchura, tipo de transferencia, arbitraje) son 3.4.</p></div><p class="st__ojo"><strong>SCSI</strong> está definido en una línea en la <strong>p. 80</strong> y comparado con FireWire en la <strong>p. 260</strong>: el protocolo y el arbitraje no los cubre. El <strong>Intel Core i7</strong> no aparece: el libro es de 2006 y el i7 salió en 2008.</p></section>

[Ir a la ficha](temas/buses.md)

## Von Neumann y pila

<section class="st" data-tema="von-neumann-y-pila"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 3</span><span class="st__ct">Perspectiva de alto nivel del funcionamiento y de las interconexiones</span><span class="st__cp">pp. 57–102</span></p><ul class="st__secs"><li><span class="st__num">3.1</span><span class="st__t">Componentes del computador</span><span class="st__p">p.&nbsp;58</span></li><li><span class="st__num">3.2</span><span class="st__t">Funcionamiento del computador</span><span class="st__p">p.&nbsp;61</span></li></ul><p class="st__nota">El modelo de von Neumann y el ciclo de instrucción básico.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 10</span><span class="st__ct">Repertorios de instrucciones: características y funciones</span><span class="st__cp">pp. 347–406</span></p><ul class="st__secs"><li><span class="st__num">10.1</span><span class="st__t">Características de las instrucciones máquina</span><span class="st__p">p.&nbsp;350</span></li><li><span class="st__num">10.4</span><span class="st__t">Tipos de operaciones</span><span class="st__p">p.&nbsp;361</span></li></ul><p class="st__nota">Los <strong>elementos de una instrucción</strong> y el número de direcciones son 10.1. <strong>Llamada a procedimiento, retorno y el uso de la pila para el pasaje de parámetros</strong> están dentro de 10.4, al final.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 11</span><span class="st__ct">Repertorio de instrucciones: modos de direccionamiento y formatos</span><span class="st__cp">pp. 407–436</span></p><ul class="st__secs"><li><span class="st__num">11.1</span><span class="st__t">Direccionamiento</span><span class="st__p">p.&nbsp;409</span></li><li><span class="st__num">11.3</span><span class="st__t">Formatos de instrucciones</span><span class="st__p">p.&nbsp;420</span></li></ul><p class="st__nota"><strong>Los modos de direccionamiento que las fil. 59–62 dan sólo como esquemas</strong> están desarrollados uno por uno en 11.1, pp. 408–415, con la figura 11.1 y la tabla 11.1. Es de donde salió esa parte de la ficha.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 12</span><span class="st__ct">Estructura y funcionamiento del procesador</span><span class="st__cp">pp. 437–484</span></p><ul class="st__secs"><li><span class="st__num">12.2</span><span class="st__t">Organización de los registros</span><span class="st__p">p.&nbsp;440</span></li><li><span class="st__num">12.3</span><span class="st__t">Ciclo de instrucción</span><span class="st__p">p.&nbsp;446</span></li></ul><p class="st__nota">El ciclo de instrucción detallado, con el ciclo indirecto.</p></div></section>

[Ir a la ficha](temas/von-neumann-y-pila.md)

## Segmentación de cauce

<section class="st" data-tema="segmentacion"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 12</span><span class="st__ct">Estructura y funcionamiento del procesador</span><span class="st__cp">pp. 437–484</span></p><ul class="st__secs"><li><span class="st__num">12.1</span><span class="st__t">Organización del procesador</span><span class="st__p">p.&nbsp;438</span></li><li><span class="st__num">12.4</span><span class="st__t">Segmentación de instrucciones</span><span class="st__p">p.&nbsp;449</span></li></ul><p class="st__nota">12.4 es <strong>el tema entero</strong>: la estrategia de segmentación, el diagrama de tiempos y las prestaciones. El libro usa un cauce de 6 etapas (FI, DI, CO, FO, EI, WO) y no el de 5 del nanoMIPS: <strong>los nombres no coinciden con los de la clase 4</strong>, aunque la idea sí.</p></div></section>

[Ir a la ficha](temas/segmentacion.md)

## Soluciones a los riesgos de segmentación

<section class="st" data-tema="soluciones-segmentacion"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 12</span><span class="st__ct">Estructura y funcionamiento del procesador</span><span class="st__cp">pp. 437–484</span></p><ul class="st__secs"><li><span class="st__num">12.4</span><span class="st__t">Segmentación de instrucciones</span><span class="st__p">p.&nbsp;449</span></li></ul><p class="st__nota">Dentro de 12.4: <strong>el tratamiento de saltos</strong> —predicción, salto retardado, precaptación, buffer de bucles y las dos cadenas de captación—, que es la mitad de la clase 5.</p></div><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 13</span><span class="st__ct">Computadores de repertorio reducido de instrucciones (RISC)</span><span class="st__cp">pp. 485–526</span></p><ul class="st__secs"><li><span class="st__num">13.5</span><span class="st__t">Segmentación en RISC</span><span class="st__p">p.&nbsp;506</span></li></ul><p class="st__nota"><strong>El salto retardado y la planificación del compilador</strong> están acá, con el ejemplo paso a paso.</p></div></section>

[Ir a la ficha](temas/soluciones-segmentacion.md)

## RISC vs CISC

<section class="st" data-tema="risc-cisc"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 13</span><span class="st__ct">Computadores de repertorio reducido de instrucciones (RISC)</span><span class="st__cp">pp. 485–526</span></p><ul class="st__secs"><li><span class="st__num">13.1</span><span class="st__t">Características de la ejecución de instrucciones</span><span class="st__p">p.&nbsp;489</span></li><li><span class="st__num">13.2</span><span class="st__t">Utilización de un amplio banco de registros</span><span class="st__p">p.&nbsp;493</span></li><li><span class="st__num">13.4</span><span class="st__t">Arquitectura de repertorio reducido de instrucciones</span><span class="st__p">p.&nbsp;499</span></li><li><span class="st__num">13.5</span><span class="st__t">Segmentación en RISC</span><span class="st__p">p.&nbsp;506</span></li></ul><p class="st__nota"><strong>La comparación CISC frente a RISC es la p. 504</strong>, con la tabla que es casi la misma que la de la clase 6. La <strong>ventana de registros y su buffer circular</strong> están en 13.2, con el dibujo.</p></div></section>

[Ir a la ficha](temas/risc-cisc.md)

## Procesadores superescalares

<section class="st" data-tema="superescalares"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 14</span><span class="st__ct">Paralelismo en las instrucciones y procesadores superescalares</span><span class="st__cp">pp. 527–562</span></p><ul class="st__secs"><li><span class="st__num">14.1</span><span class="st__t">Visión de conjunto</span><span class="st__p">p.&nbsp;529</span></li><li><span class="st__num">14.2</span><span class="st__t">Cuestiones relacionadas con el diseño</span><span class="st__p">p.&nbsp;533</span></li><li><span class="st__num">14.3</span><span class="st__t">El Pentium 4</span><span class="st__p">p.&nbsp;542</span></li></ul><p class="st__nota">14.1 trae <strong>superescalar frente a supersegmentado</strong> y las limitaciones (dependencia verdadera, de recursos, de salida, antidependencia). 14.2 trae <strong>el paralelismo a nivel de instrucciones, la emisión de instrucciones y el renombramiento de registros</strong>.</p></div></section>

[Ir a la ficha](temas/superescalares.md)

## Procesamiento paralelo

<section class="st" data-tema="paralelismo"><div class="st__cap"><p class="st__cab"><span class="st__cn">Cap. 18</span><span class="st__ct">Procesamiento paralelo</span><span class="st__cp">pp. 667–724</span></p><ul class="st__secs"><li><span class="st__num">18.1</span><span class="st__t">Organizaciones con varios procesadores</span><span class="st__p">p.&nbsp;670</span></li><li><span class="st__num">18.2</span><span class="st__t">Multiprocesadores simétricos</span><span class="st__p">p.&nbsp;672</span></li><li><span class="st__num">18.3</span><span class="st__t">Coherencia de caché y el protocolo MESI</span><span class="st__p">p.&nbsp;680</span></li><li><span class="st__num">18.4</span><span class="st__t">Procesamiento multihebra y multiprocesadores monochip</span><span class="st__p">p.&nbsp;686</span></li><li><span class="st__num">18.5</span><span class="st__t">Clusters</span><span class="st__p">p.&nbsp;694</span></li><li><span class="st__num">18.6</span><span class="st__t">Acceso no uniforme a memoria</span><span class="st__p">p.&nbsp;700</span></li><li><span class="st__num">18.7</span><span class="st__t">Computación vectorial</span><span class="st__p">p.&nbsp;704</span></li></ul><p class="st__nota"><strong>18.1 es la taxonomía de Flynn</strong>, con los mismos cuatro casos que la fil. 6. Y ojo: <strong>el libro pone los clusters y los NUMA en secciones separadas (18.5 y 18.6)</strong>, que es la lectura que prevalece en la ficha frente a la contradicción de la fil. 33.</p></div></section>

[Ir a la ficha](temas/paralelismo.md)
