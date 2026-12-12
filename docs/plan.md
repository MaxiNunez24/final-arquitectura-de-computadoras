<!-- Generado por scripts/gen_plan.py desde data/plan.yml.
     No editar a mano: los cambios se pierden en la próxima corrida. -->

# Plan de estudio

**Faltan 4 días.** El final es el **miércoles 16 de diciembre a las 10:00, aula 5**.


!!! danger "Seguí la misión, no esta página"
    Esta página reparte los días **como si el final fuera lo único que tenés esa semana**, y no lo es. [**La misión**](../mision/) es el mismo plan pero hora por hora y con el resto de los compromisos adentro: es la que hay que abrir cada mañana.

    Lo que sí sirve de acá es el **reparto por bloques** y el **peso en el banco** de cada tema, que es de donde la misión saca el orden.

!!! tip "Cómo usar esta página"
    Tildá las tareas a medida que las hacés: **se guardan en este dispositivo**. El bloque en curso aparece resaltado y los que ya pasaron se atenúan. Dedicación: **3 h por día** entre semana, **4 a 5 h el fin de semana**.

## De un vistazo

| Cuándo | Foco | Temas | Peso en el banco |
|---|---|---|---:|
| **12/12** | Sábado | Memoria caché, Interrupciones, Entrada/Salida, DMA — Acceso Directo a Memoria | 48 % |
| **13/12** | Domingo | Segmentación de cauce, Soluciones a los riesgos de segmentación, Procesadores superescalares | 28 % |
| **14/12** | Lunes | Procesamiento paralelo, Buses, RISC vs CISC, Von Neumann y pila | 24 % |
| **15/12** | Martes | — | 0 % |

!!! warning "De dónde sale este reparto"
    El **orden de los temas no es criterio propio**: sale de la [tabla de frecuencia](finales/frecuencia.md), que cuenta apariciones reales en los finales relevados. Lo que más se tomó va primero, con más días por delante para que decante.

    **Las horas sí son una estimación**, hecha sobre el tamaño de cada ficha más el tiempo de escribir a mano y corregir.

## La rutina de cada tema

Se repite **en todos los temas**, y el orden importa: las preguntas van **antes** que la ficha, y la teoría al final y sólo como parche.

| | Paso | Tiempo |
|---:|---|---:|
| **1** | **Leé los enunciados reales del tema en el banco**<br><small>No para contestarlos: para saber qué te van a pedir. Vas a leer distinto sabiendo que el enunciado dice «esquematice la estructura interna del PIC».</small> | 3 min |
| **2** | **Leé la ficha, parando en cada «Comprobación rápida»**<br><small>Rápido, pero parando en los checkpoints: están puestos justo donde se pierde el concepto. Si fallás uno, releé ESA sección y seguí. A esta altura no hay tiempo de releer fichas enteras.</small> | 25 min |
| **3** | **Cerrá todo y escribí UNA respuesta a mano**<br><small>Sin material, sin buscar nada, cronometrado. Éste es el paso que cuenta y es el primero que se cae cuando falta tiempo. Defendelo: es literalmente lo que vas a hacer el miércoles.</small> | 20 min |
| **4** | **Corregite con la rúbrica**<br><small>Tildá punto por punto lo que sí escribiste. Lo que quedó sin tildar es tu lista de repaso del martes, y casi nunca es lo que esperabas.</small> | 7 min |
| **5** | **Quiz y afirmaciones falsas del tema**<br><small>Para pescar lo que no sabías que no sabías.</small> | 5 min |

**Total por tema: 1 h 00.**

## Todos los días

- **[Fichas de recuperación activa](../practica/fichas/)** (15 min) — De los temas que ya viste, no del de hoy. Es lo que evita que lo del jueves se te haya borrado para el martes.
- **[Una lección de El camino](../practica/camino/)** (10 min) — Para los días en que cuesta arrancar: sentarse a estudiar caché es una decisión, apretar «Seguir» no. Tiene meta diaria y racha, y cuando cumplís la meta te manda a escribir en vez de pedirte otra lección.

## Día por día

<div class="pract" data-tipo="plan" data-datos="d-plan"></div>
<script type="application/json" id="d-plan">{"bloques":[{"id":"D1","rango":"12/12","titulo":"Sábado — Los cuatro más tomados","porque":"Caché, interrupciones, E/S y DMA son el 48 % del banco. Si el miércoles sólo te entraran cuatro temas, querés que sean éstos. Van primero y en días hábiles porque son dos por día y entran en tres horas: caché e interrupciones el jueves, E/S y DMA el viernes, que es la ficha más corta de las once.","tareas":[{"titulo":"INSCRIBIRME — la ventana cierra el domingo 13/12","detalle":"Si todavía no lo hiciste, es lo primero del plan y va HOY. Abrió el 07/12 y cierra el 13. Es el único punto de esta página que no se arregla estudiando más, y sin él lo demás no sirve de nada.","enlace":""},{"titulo":"Memoria caché","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/memoria-cache/"},{"titulo":"Interrupciones","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/interrupciones/"},{"titulo":"Entrada/Salida","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/entrada-salida/"},{"titulo":"DMA — Acceso Directo a Memoria","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/dma/"}],"metas":["INSCRIPCIÓN HECHA. Verificada en Guaraní, no «me parece que sí».","Los 4 temas leídos con sus checkpoints contestados.","4 respuestas a mano, una por tema, cronometradas y corregidas.","El esquema del PIC y el del módulo de E/S dibujados de memoria."],"aviso":"Estos cuatro son los que más veces vas a necesitar y los que más tiempo tienen para decantar. No los apures para «llegar a ver todo»: es mejor tener cuatro temas sólidos y uno flojo que once a medias.","vencido":false,"actual":true},{"id":"D2","rango":"13/12","titulo":"Domingo — El bloque del cauce","porque":"Segmentación, sus soluciones y superescalares son un solo hilo y suman el 28 % del banco: los riesgos no se entienden sin las soluciones, y el superescalar es la evolución de los dos. Son tres temas en un día, pero es sábado y van juntos, que es como mejor entran.","tareas":[{"titulo":"Segmentación de cauce","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/segmentacion/"},{"titulo":"Soluciones a los riesgos de segmentación","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/soluciones-segmentacion/"},{"titulo":"Procesadores superescalares","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/superescalares/"}],"metas":["El cauce de 5 etapas dibujado de memoria con los 3 riesgos marcados.","3 respuestas a mano: los riesgos, las soluciones y las políticas de emisión.","Poder explicar en voz alta de dónde sale el dato en el forwarding LW→SW."],"aviso":"El punto que más se pierde: la segmentación NO acelera cada instrucción, mejora el throughput. Si no lo escribís con esas palabras, lo perdés.","vencido":false,"actual":false},{"id":"D3","rango":"14/12","titulo":"Lunes — Los cuatro que faltan","porque":"Paralelismo, buses, RISC y von Neumann cierran el programa. Son cuatro en un día, pero tres tienen las fichas más cortas del sitio y es el bloque de menor peso del banco (24 %). Si el plan se atrasa, ES ACÁ donde se recorta —nunca en el simulacro del lunes—.","tareas":[{"titulo":"Procesamiento paralelo","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/paralelismo/"},{"titulo":"Buses","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/buses/"},{"titulo":"RISC vs CISC","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/risc-cisc/"},{"titulo":"Von Neumann y pila","detalle":"La rutina completa: banco → ficha con checkpoints → chips → respuesta a mano → rúbrica → quiz.","enlace":"../temas/von-neumann-y-pila/"}],"metas":["Los 11 temas con al menos una respuesta escrita a mano.","La taxonomía de Flynn y la jerarquía de buses dibujadas de memoria.","Las características RISC vs CISC enumeradas sin mirar."],"aviso":"Von Neumann tiene la ficha más larga del sitio (8.500 palabras, el doble que cualquier otra) porque absorbió la clase 1 entera. Con un día de por medio NO la leas completa: andá a pila, subrutinas, pasaje de parámetros y máquinas de N direcciones, que es lo que aparece en los finales. Ciclo de instrucción, decisiones de diseño, endianness y modos de direccionamiento son material nuevo de la clase 1 y no figuran en el banco: pasalos por arriba y volvé el martes si sobra tiempo.","vencido":false,"actual":false},{"id":"D4","rango":"15/12","titulo":"Martes — El simulacro y los errores","porque":"Nada nuevo. Estos dos días comprueban que podés escribir 5 puntos en 3 horas, que es lo que realmente se evalúa. UN simulacro completo el lunes —no dos: el martes hace más falta para tapar lo que el simulacro destape— y el martes sólo lo que falló.","tareas":[{"titulo":"Lunes: un simulacro completo, 3 horas reloj, a mano","detalle":"Elegí uno del banco y hacelo en serio: sin material, con reloj, en hoja. No importa el puntaje, importa si llegás a contestar los 5 puntos. Después corregilo con las rúbricas y anotá los huecos.","enlace":"../practica/simulacro/"},{"titulo":"Martes: repaso dirigido SÓLO por errores","detalle":"Los puntos que la rúbrica dejó sin tildar, y nada más. No abras un tema que salió bien: a esta altura eso es ansiedad disfrazada de estudio.","enlace":""},{"titulo":"Martes: una vuelta de fichas de recuperación activa","detalle":"Los 44 enunciados del banco, de memoria, sin escribir la respuesta entera: sólo decir en voz alta qué tiene que aparecer. Es el repaso más eficiente que hay a esta altura.","enlace":"../practica/fichas/"}],"metas":["Simulacro completo entregado dentro de las 3 horas y corregido.","Hoja única con los errores recurrentes.","Las 44 fichas pasadas al menos una vez."],"aviso":"El martes cerrá la carpeta temprano. Dormir bien rinde más que la última hora de repaso, y el examen es a las 10 de la mañana.","vencido":false,"actual":false}]}</script>


## Qué NO hacer

- No abras el Stallings. Es el texto base de la cátedra, pero son 823 páginas y el final se toma de las filminas. Lo poco que el sitio tomó del libro —temporización asíncrona, SCSI y los modos de direccionamiento— ya está en las fichas y marcado como tal. Abrirlo ahora es cambiar seis horas de estudio dirigido por seis horas de lectura.
- No releas las teorías completas. Son 12 PDFs de ~50 filminas. Las fichas ya son esa condensación con la cita al pie; la teoría se abre sólo para el punto que falló.
- No dejes «escribir a mano» para el final. Es el error que hunde este plan: entendés leyendo y no podés redactar. Si un día tenés que elegir, salteá la lectura y escribí igual.
- No estudies los TODOs como si fueran tuyos. Quedan tres huecos reales: el Intel Core i7 (ninguna fuente lo desarrolla), el ejemplo numérico de DMA y el protocolo de SCSI. Si caen, se contesta lo que sí está y se aclara el límite.
- No confundas el juego con estudiar. El camino y el quiz entrenan reconocer; el examen te pide producir. A seis días son entrada en calor, no reemplazo.
- No hagas dos simulacros. El segundo te come el martes, que es el día que tapa lo que el primero destape.
- No arranques un tema nuevo el martes.

<p class="fuentes">Fuente del reparto: <code>data/banco-finales.yml</code> (frecuencia real de los finales). El plan y los tiempos: <code>data/plan.yml</code>.</p>
