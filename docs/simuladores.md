# Los tres simuladores de la materia

En la cursada se usan **tres** simuladores distintos, y en el final conviene
tener claro cuál es cuál: los enunciados viejos nombran uno y los nuevos otro,
hablando de la misma máquina.

El final es **escrito y teórico** y **no se toma assembly**, así que esta página
no es para programar: es para poder decir qué simulador es cada uno, qué modelo
de máquina representa y qué se hizo con él, por si un enunciado lo nombra al
pasar.

| Simulador | Dónde se usa | Qué modela |
|---|---|---|
| **MSX88** | Las **teorías** (clase 1, clase 2 y su anexo) | Una **versión simplificada del i8088** |
| **VonSim** | Las **prácticas 2 y 3** (E/S e interrupciones por hardware) | La misma máquina, con PIC, PIO, Handshake y dispositivos |
| **WinMIPS64** | La **práctica 4** y el **anexo de la clase 6** | Un **MIPS64**, procesador de set reducido (**RISC**) |

!!! warning "MSX88 y VonSim no son dos máquinas distintas"
    Las teorías están escritas sobre **MSX88** y las prácticas resueltas AC24 y
    AC25 usan **VonSim**. **Las direcciones de los registros del PIC coinciden**:
    es el mismo modelo de máquina con otra herramienta. Si un enunciado viejo
    dice MSX88 y uno nuevo dice VonSim, están hablando de lo mismo. Ya está
    anotado en la ficha de [Entrada/Salida](temas/entrada-salida.md).

!!! danger "La cátedra llama RISC al WinMIPS64, pero no llama CISC al 80x86"
    El objetivo de la práctica 4 dice, textual, que es para *"procesadores con
    sets reducidos de instrucciones (RISC)"*. En cambio, **la clase 6 nunca
    nombra al 8086 ni al 80x86**: su apartado «Procesadores CISC» desarrolla el
    estudio de uso de instrucciones **sobre VAX, PDP-11 y MC68000**.

    Decirle «el CISC» al MSX88/VonSim es la abreviatura que usa todo el mundo y
    probablemente se entienda, pero **no sale de las filminas**. Si en el final
    hay que defender que una máquina es CISC o RISC, conviene hacerlo con **las
    características que la clase 6 sí enumera**, no con el nombre del simulador.
    Están en la ficha de [RISC vs CISC](temas/risc-cisc.md).

---

## MSX88

Es el simulador con el que están escritas las teorías. La clase 1 le dedica las
**fil. 68–71**: la pantalla del simulador y el repertorio de instrucciones
repartido en tres grupos.

| Grupo | Filmina |
|---|---|
| Instrucciones de **movimiento de datos** | fil. 69 |
| Instrucciones **aritméticas y lógicas** | fil. 70 |
| Instrucciones de **control de programa** | fil. 71 |

Las reglas de los operandos que acompañan esas tablas:

- `dest`/`fuente` pueden ser **reg/reg, reg/mem, reg/op.inm, mem/reg,
  mem/op.inm**, y `mem` puede ser **una etiqueta** (direccionamiento directo) o
  **`[BX]`** (indirecto).
- Algunas instrucciones admiten **sólo registros de 16 bits**.
- En las de **entrada/salida**, `dest`/`fuente` son **AL/mem, AX/mem, AL/DX,
  AX/DX** (y al revés), y ahí `mem` tiene que ser una **dirección entre 0 y
  255** —un inmediato o una etiqueta—.
- En las **aritméticas y lógicas**, `dest` sólo puede ser **mem o reg**.
- En las de **control de programa**, `mem` es **la dirección de memoria llamada
  etiqueta**.

Lo demás que la materia dice del MSX88 ya está repartido en las fichas:

- **Bus de direcciones de 16 bits → 64 K lugares.** Es el caso concreto de que
  el ancho del bus de direcciones determina la máxima memoria posible.
  → [Buses](temas/buses.md)
- **Registros del PIC a partir de la dirección `20H`**, vectores preasignados e
  interrupciones de hardware preasignadas. → [Interrupciones](temas/interrupciones.md)
- **`IRET` extrae 6 bytes de la pila**: 4 de dirección de retorno + 2 del
  registro de estado. → [Von Neumann y pila](temas/von-neumann-y-pila.md)
- **El SP apunta al último elemento apilado** (criterio i80x86).
  → [Von Neumann y pila](temas/von-neumann-y-pila.md)

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 68–71;
<code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 37–45;
<code>Teorías/2 anexo clase 02 ejer_int_en _MSX88.pdf</code>;
<code>Teorías/7 anexo clase 07 sobre_buses.pdf</code>.</p>

---

## VonSim

Es el de las prácticas. Lo que cambia respecto del MSX88 no es el procesador
sino **los dispositivos que se le enchufan**, y eso es lo que hay que reconocer
si aparece en un enunciado.

### Llaves y Luces

| Qué | Dónde se conecta |
|---|---|
| Las **llaves** | Al puerto **PA** del PIO (`30h`) |
| Las **luces** | Al puerto **PB** del PIO (`31h`) |

Los registros de control son **CA** (`32h`) y **CB** (`33h`), que configuran
cada bit del puerto como entrada o salida.

### Impresora (PIO)

| Qué | Dónde se conecta |
|---|---|
| El **puerto de datos** de la impresora | Al puerto **PB** del PIO |
| El bit de **busy** | Al **bit 0** del puerto PA |
| El bit de **strobe** | Al **bit 1** del puerto PA |

El programa tiene que **esperar a que `busy` esté apagado**, después **enviar el
carácter**, y después **mandar el flanco ascendente por `strobe`**. Es el
protocolo Centronics a mano.

### Impresora (Handshake)

El **Handshake** es un dispositivo hecho específicamente para la impresora con
protocolo Centronics. La diferencia con el PIO es exactamente una:

> **No hay que mandar el flanco ascendente a mano**: al escribir un valor en su
> registro `DATA`, el propio Handshake manda el flanco.

El desarrollo completo del PIO, el Handshake y la consulta de estado está en la
ficha de [Entrada/Salida](temas/entrada-salida.md); el del PIC, con sus tres
registros, en la de [Interrupciones](temas/interrupciones.md).

<p class="fuentes">Fuente: <code>Prácticas/Practica 2 - E_S - Resolución - AC25.pdf</code>;
<code>Prácticas/Practica 3 - Interrupciones por Hardware - Resolución - AC25.pdf</code>.</p>

---

## WinMIPS64

Es el RISC de la materia. El **anexo de la clase 6** lo describe en las
**fil. 2–4**.

| Característica | Valor |
|---|---|
| Registros de uso general | **32**, `r0` … `r31`, de **64 bits** |
| | **`r0` siempre vale 0** |
| Registros de punto flotante | **32**, `f0` … `f31`, de **64 bits** |
| Memoria | **2³⁰ palabras** de 32 bits cada una |
| Longitud de instrucción | **1 palabra (32 bits)**, todas iguales |
| Acceso a memoria | **Limitado a 2 instrucciones**: **LOAD** y **STORE** |

Esas cuatro últimas filas **son** las características del enfoque RISC que
enumera la clase 6: formato fijo, pocos modos, y sólo load/store tocan memoria.

### Las 5 etapas

El cauce del MIPS del simulador es **IF → ID → EX → MEM → WB**:

| Etapa | Qué hace |
|---|---|
| **IF** — búsqueda | Se accede a memoria por la instrucción y se incrementa el PC |
| **ID** — decodificación / búsqueda de operandos | |
| **EX** — ejecución | Tiene tres unidades de punto flotante aparte: **FP Multiplier**, **FP Adder** y **FP-DIV** |
| **MEM** — memoria | |
| **WB** — escritura | |

!!! note "Son las mismas 5 etapas del nanoMIPS, con otros nombres"
    El procesador de referencia de las clases 4 y 5 es el **nanoMIPS**, y su
    cauce es **F / D / X / M / W**. El MIPS64 del WinMIPS64 es distinto pero
    compatible: **mismas 5 etapas**, nombradas **IF / ID / EX / MEM / WB**.
    → [Segmentación de cauce](temas/segmentacion.md)

### Tipos de instrucción

La práctica 4 clasifica el repertorio en cinco tipos: **SI** (salto
incondicional), **SC** (salto condicional), **LMEM** (lectura de memoria),
**EMEM** (escritura de memoria) y **AL** (aritmético-lógica):

| Tipo | Instrucciones |
|---|---|
| **SI** — salto incondicional | `j`, `jal`, `jr` |
| **SC** — salto condicional | `beq`, `beqz`, `bnez` |
| **LMEM** — lectura de memoria | `ld`, `lb`, `lbu`, `lw`, `lwu` |
| **EMEM** — escritura de memoria | `sb`, `sd`, `sw` |
| **AL** — aritmético-lógicas | `and`, `andi`, `or`, `ori`, `xor`, `xori`, `dadd`, `daddi`, `ddiv`, `slt`, `slti` |
| Ninguno de los cinco | `halt`, `nop` |

**En WinMIPS64 no existen `PUSH` ni `POP`**: la pila se maneja a mano con
`daddi` sobre el puntero y `sd`/`ld`. Está desarrollado, con el ejemplo de
anidamiento y la convención de registros, en la ficha de
[Von Neumann y pila](temas/von-neumann-y-pila.md).

<p class="fuentes">Fuente: <code>Teorías/6 anexo clase 06 sobre_winmips.pdf</code>, fil. 2–4;
<code>Prácticas/Practica 4 - Resolución - AC2025.pdf</code>, parte 1, ej. 1 y 2.</p>

---

## El ejercicio que los compara

La **práctica 4, ejercicio 2** se llama literalmente **«VonSim vs WinMIPS64»** y
pide emparejar instrucciones de uno con instrucciones del otro. El enunciado
aclara dos cosas que son, en sí mismas, la respuesta conceptual:

> …algunas de las instrucciones del VonSim pueden hacerse de **distintas formas**
> en WinMIPS64, y otras **no pueden hacerse con una sola instrucción**.

Es decir: **una instrucción de la máquina de formato variable puede necesitar
varias del RISC**, que es exactamente el costo que la clase 6 pone del lado del
RISC a cambio del formato fijo y del cauce parejo.

La columna del VonSim del ejercicio son `mov`, `add`, `inc`, `dec`, `or`, `jmp`,
`call` y `hlt`, en sus variantes con registro, con inmediato y con variable. La
del WinMIPS64 son `ld`, `sd`, `halt`, `jal`, `j`, `or`, `ori`, `dadd` y `daddi`,
también en variantes.

<!-- TODO: falta en fuentes — el emparejamiento resuelto del ejercicio está
     dibujado con flechas en el PDF y no se puede extraer como texto. No se
     transcribe acá porque reconstruirlo a ojo sería inventarlo. -->

!!! note "El emparejamiento resuelto no está acá"
    En el PDF de la resolución las correspondencias están **dibujadas con
    flechas**, no escritas, así que no se pueden transcribir con fidelidad.
    Están en `Prácticas/Practica 4 - Resolución - AC2025.pdf`, parte 1, ej. 2.

<p class="fuentes">Fuente: <code>Prácticas/Practica 4 - Resolución - AC2025.pdf</code>, parte 1, ej. 2.</p>
