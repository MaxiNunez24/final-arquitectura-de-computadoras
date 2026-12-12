# Sitio de estudio — Arquitectura de Computadoras (UNLP)

Contexto para futuras sesiones. Leer entero antes de tocar contenido.

## Qué es esto

Sitio **Astro + Starlight** para estudiar el **final de Arquitectura de
Computadoras** (UNLP). El material fuente vive en `./fuentes/` y **no está
versionado** (está en `.gitignore`: son PDFs pesados y material de cátedra).

!!! danger "El 10/12/2026 MkDocs dejó de construirse"
    Astro es el sitio entero. **Punto de retorno: el tag `mkdocs-v1`.**

    **`docs/` sigue siendo la fuente de verdad.** Los 5 generadores de siempre
    escriben ahí, y `scripts/a_astro.py` lo traduce a
    `web/src/content/docs/` en cada build. Esa carpeta **está en
    `.gitignore`**: no se versiona ni se edita a mano.

    | | Dónde |
    |---|---|
    | Contenido | `docs/` (igual que siempre) |
    | Config de Astro | `web/astro.config.mjs` |
    | Conversor | `scripts/a_astro.py` |
    | Motor de widgets | **`docs/assets/javascripts/practica.js`** ← la fuente de verdad |
    | Animaciones | `web/public/escenas/*.js` + `web/public/motor.min.js` |
    | Estilos propios de Starlight | `web/src/styles/astro.css` |

    **TODO EL CONTENIDO VA EN `.md`, NUNCA EN `.mdx`.** Los 46 widgets llevan
    su JSON embebido en un `<script>`, y MDX lee esa `{` como expresión JSX y
    **rompe el build** (`Could not parse expression with acorn`). Por eso no se
    pueden usar los componentes de Starlight, y las pestañas y las grillas de
    tarjetas se emiten como HTML propio que levantan `pestanas.js` y el CSS.

    Flujo local:

    ```bash
    python3 scripts/gen_practica.py   # como siempre, escribe docs/
    python3 scripts/a_astro.py        # traduce docs/ -> web/src/content/docs/
    cd web && npm run build           # o npm run dev
    ```

**Fecha del final: miércoles 16/12/2026, 10:00, Aula 5. CONFIRMADA.** Se lee
principalmente desde el celular → el diseño es mobile-first y eso no es
negociable.

!!! danger "Quedan 6 días: el plan está en modo examen"
    Actualizado el **10/12/2026**. `data/plan.yml` tiene
    `meta.final: 2026-12-16` y **`fecha_confirmada: true`**.

    **La cátedra publicó la mesa el 8/12** en
    `weblidi.info.unlp.edu.ar/catedras/arquitectura/`, bajo «Mesa siguiente»:
    *Día: Miércoles 16 de Diciembre · Horario: 10:00 h · Aula: 5*. Coincide con
    la fecha que se había deducido del calendario de la facultad en noviembre.

    **La inscripción al 2º llamado cerraba el 13/12.** Si esto se lee después
    de esa fecha, ya no hay nada que hacer al respecto.

    **El plan se reescaló de 24 días a 6** y cambió de forma: los bloques ya no
    son semanas sino días, y dos duran un solo día. Reparto por peso en el
    banco, que es lo que decide qué se recorta si falta tiempo:

    | Bloque | Cuándo | Qué | Peso |
    |---|---|---|---|
    | D1 | jue 10 – vie 11 | caché, interrupciones, E/S, DMA | **48 %** |
    | D2 | sáb 12 | segmentación, soluciones, superescalares | 28 % |
    | D3 | dom 13 | paralelismo, buses, RISC, von Neumann | 24 % |
    | D4 | lun 14 – mar 15 | un simulacro y el repaso por errores | — |

    **La rutina por tema bajó de 1 h 40 a 1 h.** Se recortaron los chips y 15
    min de lectura; **no** se tocaron escribir a mano ni corregirse con la
    rúbrica, que es lo único que entrena lo que se evalúa.

!!! warning "Mirá el reloj, no las notas viejas"
    El plan de estudio se armó una vez sobre una fecha **supuesta**, sacada de
    una nota de este mismo archivo en vez del reloj del sistema, y quedó
    corrido dos días. Antes de tocar `data/plan.yml` o cualquier cosa con
    fechas: `date`.

    `scripts/gen_plan.py` **aborta** en dos casos: si `meta.final` ya pasó, y
    si el bloque más temprano arranca antes de hoy. Desde el **10/12/2026** el
    generador también escribe los bloques de un solo día con una sola fecha
    («12/12», no «12/12 al 12/12»), dice «bloque» en vez de «semana» —en la
    página y en el widget— y respeta `primero: true` en una tarea `extra`, que
    la pone al principio del bloque. Lo último hizo falta para la inscripción:
    es una tarea con fecha de cierre y quedaba última, detrás de cuatro temas. El segundo chequeo recién
    existe desde el **22/11/2026**: este archivo venía afirmando que estaba y
    en realidad no, así que un plan de 28 días sobre 24 disponibles pasaba
    limpio y publicaba una semana 1 ya vencida.

## Contexto del examen

- Final **escrito y teórico**. **No se toma assembly.**
- **5 puntos con subincisos a) y b)**. Entra todo el programa.
- **3 horas reloj.**
- Los enunciados usan: *describa*, *analice*, *compare*, *esquematice*,
  *¿cómo…?*, *¿de qué depende…?*.

Confirmado en `fuentes/Finales/Características de los finales de Arquitectura de
Computadoras.pdf`, que además trae el programa analítico completo (5 unidades) y
la bibliografía de la cátedra (Stallings es el texto base).

---

## REGLA NÚMERO UNO — no inventar contenido

Este material se usa para rendir un examen. **Contenido inventado o "completado
con criterio propio" es peor que no tener nada.**

- Todo contenido conceptual sale de `./fuentes/`. Sin excepciones.
- Si algo no está en las fuentes: escribir `<!-- TODO: falta en fuentes -->` y
  **dejar la sección vacía**. No completar con conocimiento general del modelo.
- **No reescribir ni "mejorar" definiciones técnicas.** Transcribir el sentido
  con fidelidad.
- Los enunciados de finales van **textuales**, incluidas las erratas del
  original (`SMTP` por `SMP`, `tanoxomía` por `taxonomía`, `cause` por `cauce`).
  Marcar `[sic]` sólo cuando la errata pueda confundir al leer.

## Jerarquía de fuentes

Cuando dos fuentes se contradicen, gana la de arriba. La discrepancia se anota
con un bloque `!!! warning` explicando qué dice cada una.

1. **Teorías de cátedra** — `fuentes/Teorías/` (los dos sets: ver el aviso de la
   doble numeración). Fuente primaria.
2. **Prácticas resueltas** — `fuentes/Prácticas/Practica N - Resolución - AC25.pdf`.
   Para los "ejemplos del curso".
3. **Stallings** — `fuentes/Libro/Stallings - Organizacion y Arquitectura de
   Computadores - 7ma ed.pdf`. Es el **texto base declarado por la cátedra**, así
   que es fuente legítima, pero **no es lo que se dio en clase**: se usa sólo para
   los puntos que las filminas nombran y no desarrollan, y **siempre señalado con
   un `!!! warning`** que diga que sale del libro. Se cita por **página**.
4. **Resúmenes de alumnos** — Karim, Guaymas, Alfonso, `Resumen_*`. Sólo cuando
   ni la teoría ni el libro cubren el punto, y siempre señalados como tales.

## Convención de citas

Cada sección cierra con la fuente al pie, en un bloque con clase `fuentes`:

```html
<p class="fuentes">Fuente: <code>Teorías/02 Arq clase2 Interrupciones.pdf</code>, fil. 12–15.</p>
```

- Para las teorías (que son filminas): **filmina/s**, `fil. N` o `fil. N–M`.
- Para PDFs de texto corrido: **página**, `p. N`.
- Ruta relativa a `fuentes/`, sin el prefijo `fuentes/`.
- Si una sección mezcla dos fuentes, se citan las dos.

---

## Mapa de fuentes → temas

Las 12 teorías cubren los 11 temas de las fichas así:

| Tema (slug) | Teoría principal |
|---|---|
| `interrupciones` | `02 Arq clase2 Interrupciones.pdf` (+ `2 anexo clase 02 ejer_int_en _MSX88.pdf`) |
| `entrada-salida` | `03 Arq clase3 EntradaSalida.pdf` |
| `dma` | `03 Arq clase3 EntradaSalida.pdf` |
| `memoria-cache` | `07 Arq clase7 Memoria.pdf` |
| `segmentacion` | `04 Arq clase4 Segmentación de cauce.pdf` |
| `soluciones-segmentacion` | `05 Arq clase5 Algunas soluciones.pdf` |
| `risc-cisc` | `06 Arq clase6 RISC.pdf` (+ `6 anexo clase 06 sobre_winmips.pdf`) |
| `superescalares` | `08 Arq clase8 Procesadores Superescalares.pdf` |
| `paralelismo` | `09 Arq clase9 Procesamiento paralelo.pdf` |
| `buses` | `7 anexo clase 07 sobre_buses.pdf` |
| `von-neumann-y-pila` | **`Arq Clase1 Repaso OC.pdf`** (+ `1 anexo clase 01 sobre maq_de_Ndir.pdf`) |

!!! danger "HAY DOS SETS DE TEORÍAS CON NUMERACIÓN DISTINTA"
    El **18/8/2026** se subieron 12 archivos nuevos bajados del sitio oficial.
    Se comparó el vocabulario extraído de cada par: **11 de los 12 son los
    mismos mazos renumerados** (Jaccard 0,973–1,000 y mismo conteo de
    filminas). **Pero la numeración de clase NO coincide entre los dos sets**,
    y por eso citar «clase 4» a secas es ambiguo:

    | Tema | Set viejo (el que citan las fichas) | Set nuevo |
    |---|---|---|
    | Repaso / von Neumann / pila | *(no existía)* | **`Arq Clase1 Repaso OC.pdf`** |
    | Entrada/Salida | `03 Arq clase3` | `Arq Clase2` |
    | Interrupciones | `02 Arq clase2` | `Arq Clase3` |
    | Memoria caché | `07 Arq clase7` | `Arq clase4` |
    | Segmentación | `04 Arq clase4` | `Arq clase5` |
    | Soluciones a atascos | `05 Arq clase5` | `Arq Clase6` |
    | RISC | `06 Arq clase6` | `Arq Clase7` |
    | Superescalares | `08 Arq clase8` | `Arq Clase8` |
    | Paralelismo | `09 Arq clase9` | `Arq Clase9` |
    | Buses (anexo) | `7 anexo clase 07` | `Anexo Clase4` |
    | WinMIPS (anexo) | `6 anexo clase 06` | `Anexo Clase5` |
    | Máq. de N direcciones (anexo) | `1 anexo clase 01` | `Anexo Clase1` |

    **Las citas del sitio usan los nombres del set VIEJO** y siguen siendo
    correctas: el contenido y los números de filmina coinciden. **No hay que
    renumerar nada.** Pero si alguien dice «clase 4», preguntar de cuál set.

    **`2 anexo clase 02 ejer_int_en _MSX88.pdf` sólo existe en el set viejo**:
    no lo borres pensando que está duplicado.

!!! success "La clase 1 apareció — 131 filminas"
    `Teorías/Arq Clase1 Repaso OC.pdf` es el **único archivo genuinamente
    nuevo**, y cierra el hueco más grande que tenía el proyecto. Cubre:

    | Filminas | Contenido |
    |---|---|
    | 3–9 | Concepto de programa |
    | 10–17 | Modelo de von Neumann — IAS, y modelos de 5 y de 3 |
    | 22–26 | Elementos de una instrucción |
    | 32–40 | Decisiones de diseño del repertorio |
    | 41–48 | Técnicas de almacenamiento |
    | 49–62 | Repertorio, formato fijo y modos de direccionamiento |
    | 63–67 | **Ciclo de instrucción básico y detallado** |
    | 68–71 | Simulador MSX88 |
    | **77–86** | **PILA**: definición, PUSH/POP, y el SP en i80x86 vs. M68xxx |
    | **87–96** | **Subrutinas**: definición, ventajas, CALL/RET |
    | **97–121** | **Pasaje de parámetros**: los 3 métodos y el ejemplo completo |
    | **122–127** | **Anidamiento de subrutinas** |

    **Ya aplicado:** la ficha `von-neumann-y-pila` dejó de apoyarse en
    resúmenes de alumnos para pila, subrutinas y pasaje de parámetros, y se
    agregó la comparación **i80x86 vs. M68xxx** (fil. 79–82), que es contenido
    nuevo. Lo mismo en `rubricas.yml`, `conceptos.yml`, `ejercicios.yml` e
    `inline.yml`.

    **Lo único que sigue viniendo de resúmenes** en esa ficha son la noción de
    *cabecera*, la longitud variable y los registros de **base y límite**: la
    cátedra habla de *tope* y sólo nombra el SP. Está marcado en la propia ficha.

    **Explotada entera el 25/8/2026.** Ya están en la ficha, cada una con su
    checkpoint y sus ítems de quiz: **ciclo de instrucción** (fil. 63–67),
    **decisiones de diseño del repertorio** (32–40), **técnicas de almacenamiento**
    —big/little-endian y alineación— (41–48), **tipos de instrucciones** (49–56) y
    **modos de direccionamiento** (58–62). Lo único que queda afuera es el
    **ejemplo MSX88** (fil. 128–129), que es una corrida del simulador.

    **Ojo con las fil. 59–62:** son **esquemas sin texto descriptivo**. El
    desarrollo de cada modo salió de **Stallings cap. 11 (pp. 408–415)**, con su
    `!!! warning` correspondiente.

### Prácticas → temas

| Práctica | Tema al que alimenta |
|---|---|
| `Practica 2 - E_S - Resolución - AC25.pdf` | `entrada-salida` — PIO (PA/PB/CA/CB), protocolo Centronics (busy/strobe/data), consulta de estado |
| `Practica 3 - Interrupciones por Hardware - Resolución - AC25.pdf` | `interrupciones` — registros del PIC con ejemplos, tabla de IMR, CLI/STI, EOI, la regla del ×4 para el vector |
| `Practica 4 - Resolución - AC2025.pdf` | `von-neumann-y-pila` y `risc-cisc` — convención de registros MIPS, `jal`/`jr`, anidamiento, PUSH/POP a mano, pasaje por registros/referencia/pila |

!!! note "Las prácticas usan VonSim y WinMIPS64; las teorías, MSX88"
    Las teorías (clase 2 y su anexo) están escritas sobre **MSX88**; las prácticas
    resueltas AC24/AC25 usan **VonSim** y **WinMIPS64**. Las direcciones de los
    registros del PIC coinciden. **No es una contradicción**: es el mismo modelo de
    máquina con distinta herramienta. Ya está anotado en la ficha de
    `entrada-salida`.

## Trampas ya verificadas en las fuentes

No volver a investigar esto, ya está confirmado con `sha256sum` y análisis de texto:

- `Arquitectura_finales_parte1.pdf` y `SF - AC Final - 40.pdf` son **el mismo
  archivo** (sha256 idéntico). Citar una sola vez.
- `Finales arq Alfonso _resueltos.docx` y `Preguntas del Final Arquitectura
  Hasta 2014.pdf` comparten el **99,1%** del vocabulario: mismo documento, dos
  formatos. Se cita el PDF, que conserva mejor el formato de las fechas.
- Los 3 PDFs de `Set de Instrucciones/` están **duplicados** dentro de
  `Finales/` (sha256 idéntico).
- `Finales 2010.docx` **no trae finales** pese al nombre: es un único desarrollo
  respondido sobre buses, con 6 imágenes del anexo de la clase 07.
- ~~`2015 - AC Final - 01.pdf` es una **imagen escaneada**~~ — **BORRADO el
  25/8/2026 por decisión del usuario.** Era un escaneo CCITT 1656×2339 sin capa
  de texto, sin `tesseract` disponible para OCR, y de hace más de diez años. Con
  44 preguntas canónicas y 12 simulacros completos ya en el banco, transcribirlo
  a mano no aportaba. Salió de `fuentes/Finales/`, de `banco-finales.yml` y de
  `docs/todos.md`. **No hay que volver a buscarlo.**
- ~~**`nanoMIPS` no aparece en ninguna fuente**~~ — **CORREGIDO en la Tarea 3.**
  Ese chequeo se hizo **antes de que se subieran las teorías**. El **nanoMIPS es el
  procesador de referencia de la clase 4 entera** (`04 Arq clase4 Segmentación de
  cauce.pdf`, fil. 4–26 y 45–54) y reaparece en la clase 5. **El diagrama del cauce
  de 5 etapas con riesgos sí tiene fuente.** El `6 anexo clase 06 sobre_winmips.pdf`
  es material del **MIPS64/WinMIPS64**, que es distinto pero compatible: mismas 5
  etapas, con los nombres IF/ID/EX/MEM/WB en lugar de F/D/X/M/W.

- **`09 Arq clase9` se contradice sobre dónde cae el cluster.** Fil. 6, 17 y 26 lo
  clasifican como **MIMD de memoria distribuida** (separado de NUMA, que es memoria
  compartida), pero fil. 33 pone *"Ej: Cluster"* como ejemplo de **NUMA** y fil. 31
  llama NUMA al SGI Origin dentro del apartado de clusters. **Prevalece fil. 6/17/26**;
  ya está documentado con un `!!! warning` en la ficha de `paralelismo`.

- **CLASE 4 Y CLASE 5 SE CONTRADICEN EN LOS CICLOS DE PARADA.** Verificado en
  los PDF originales el 10/12/2026, con la **misma justificación del medio
  ciclo** en las dos:

    - **Clase 4, fil. 62:** *«Se retrasa la decodificación D de la instrucción
      `ADD R3,R1,R4` **3 ciclos**»*.
    - **Clase 5, fil. 10:** *«…entonces agregando **2 ciclos de parada**, como
      se muestra…»* —y es la que trae el cronograma dibujado—.

    **No es un error de transcripción del sitio.** Documentado con un aviso en
    la ficha de `segmentacion`. Por eso la animación del cauce **no anima ese
    ejemplo**: anima el forwarding `LW`→`SW`, que las filminas dan sin
    contradicción. No "arreglar" ninguno de los dos números.

- **Erratas de las propias filminas ya detectadas.** `09 Arq clase9` fil. 14 dice
  *"no cumplen los requisitos para ser exactamente tipo **SIMD**"* hablando de MISD.
  Marcado con `[sic]` en la ficha.

- **Temas nombrados pero no desarrollados en las fuentes de cátedra** (quedaron con
  TODO en las fichas):
    - **SCSI** — aparece sólo en los esquemas de jerarquía de buses (`7 anexo clase
      07`, fil. 14 y 38), sin ninguna filmina que lo explique.
    - **Temporización asíncrona de bus** — fil. 22 es **sólo el cronograma**
      (MSYN/SSYN), sin texto descriptivo, a diferencia de la síncrona (fil. 20).
    - **Intel Core i7** — fil. 41 es una imagen sin texto ni cálculo de anchos de
      banda, a diferencia del resto de los chipsets.
    - **Ejemplo numérico de DMA** — la clase 3 desarrolla el ejemplo
      impresora/disco sólo para comparar espera vs. interrupción; **no lo extiende
      al DMA**.

---

## Estructura del repo

```
data/banco-finales.yml     Fuente de verdad del banco de finales
data/rubricas.yml          Checklists de autocorrección ("qué tiene que aparecer")
data/ejercicios.yml        Quiz, afirmaciones falsas y elección de diagrama
data/plan.yml              Plan de estudio en bloques semanales RELATIVOS
data/conceptos.yml         Chips de "¿qué no puede faltar?" y secuencias a ordenar
data/inline.yml            Checkpoints que se inyectan DENTRO de docs/temas/*.md
data/diagramas.yml         Los 15 diagramas mnemotécnicos (forma + nodos + descripciones)
data/stallings.yml         Qué capítulo y qué páginas de Stallings cubren cada tema
scripts/gen_banco.py       Genera docs/finales/ desde el YAML
scripts/gen_practica.py    Genera docs/practica/ desde los 3 YAML
scripts/gen_plan.py        Genera docs/plan.md desde plan.yml + banco-finales.yml
data/mision.yml            Cronograma hora por hora de los últimos días
scripts/gen_mision.py      Genera docs/mision.md (mision + rubricas + banco)
scripts/gen_inline.py      Inyecta checkpoints en las fichas (idempotente, --quitar)
scripts/gen_diagramas.py   Inyecta los diagramas en las fichas (idempotente, --quitar)
scripts/gen_audio.py       Audiolibro con Piper: MP3 por tema + reproductor (--quitar)
scripts/gen_videos.py      Videos narrados de cada escena (pág. suelta + motor-animaciones)
scripts/render_puml.sh     Pre-renderiza docs/diagramas/*.puml a SVG
scripts/gen_stallings.py   Mapa de lectura del libro (idempotente, --quitar)
scripts/chequear_links.py  Links internos rotos en web/dist/ (Astro NO avisa)
docs/temas/                Las 11 fichas por tema
docs/finales/              Generado — NO editar a mano
docs/practica/             Generado — NO editar a mano
docs/practica/camino.md    El camino: la ruta de unidades y lecciones
docs/diagramas/            Los .puml versionados (los .svg se generan)
docs/assets/javascripts/practica.js    Motor de los widgets (JS plano)
docs/assets/stylesheets/practica.css
mkdocs.yml
.github/workflows/deploy.yml
```

### Flujos

```bash
python3 scripts/gen_banco.py     # tras editar data/banco-finales.yml
python3 scripts/gen_practica.py  # tras editar cualquiera de los 3 YAML de data/
python3 scripts/gen_plan.py      # tras editar data/plan.yml
python3 scripts/gen_mision.py    # tras editar data/mision.yml
python3 scripts/gen_inline.py    # tras editar data/inline.yml
python3 scripts/gen_inline.py --quitar   # saca los checkpoints de las fichas
python3 scripts/gen_diagramas.py # tras editar data/diagramas.yml
python3 scripts/gen_stallings.py # tras editar data/stallings.yml
python3 scripts/gen_audio.py     # tras cambiar el texto de una ficha (lento: ~40 min todo)
python3 scripts/gen_videos.py    # graba los videos (necesita el dev server en :4321)
bash scripts/render_puml.sh      # tras editar cualquier .puml
python3 scripts/chequear_links.py  # DESPUÉS de npm run build, antes de publicar
mkdocs build --strict            # tiene que pasar limpio
mkdocs serve                     # previsualizar
```

**`docs/finales/*.md` y `docs/practica/*.md` son generados.** Editarlos a mano
no sirve: se pisan. Los cambios van en los YAML de `data/`.

!!! warning "En local, `mkdocs build --strict` aborta con 28 warnings"
    Son **todas** por los `.svg` faltantes: están en `.gitignore` y se generan
    en el build. Corré `bash scripts/render_puml.sh` antes y quedan en cero. En
    CI ya corre en ese orden. **Si aparece un warning que no sea de un `.svg`,
    ése sí es real.**

    `mkdocs serve` **no recarga** los cambios de los archivos generados: hay que
    reiniciarlo.

**Los diagramas se pre-renderizan a SVG en el build**, no en runtime. El sitio
publicado no depende de ningún servidor PlantUML externo. Los `.puml` van
versionados; los `.svg` están en `.gitignore`.

## La sección de práctica

`docs/practica/` son **widgets de JS plano dentro del MkDocs**. No hay build
extra, ni framework, ni segundo deploy. Los datos van **embebidos en cada página**
como `<script type="application/json">`: sin `fetch` no hay rutas relativas que
romper con `use_directory_urls`, y anda con la pestaña sin señal.

### Por qué NO se replicó el stack del otro proyecto

Existe un curso hermano con **Astro + Starlight + Pyodide** (Python real
corregido en el navegador). **Acá no aplica:** este final es escrito y teórico,
**no se toma programación**. Montar un intérprete de Python para un examen donde
no se escribe una línea de código es traer la infraestructura sin la carga.

Lo que sí se tomó de ese stack es **el patrón**: teoría y práctica separadas y
linkeadas, ejercicio cada tanto, progreso en `localStorage`. Los componentes que
transfieren son opción múltiple, "encontrá el error" (reformulado como
**afirmación falsa**) y el **modo parcial** sin feedback instantáneo. Los que no
transfieren son todos los que dependen de ejecutar código.

### Los 6 formatos

| Página | Widget | De dónde salen los datos |
|---|---|---|
| `camino.md` | **Ruta de 11 unidades y 30 lecciones**: corazones, XP, racha, coronas | Junta TODO: `ejercicios.yml` + `conceptos.yml` + `inline.yml`. El orden de las unidades: `plan.yml` |
| `simulacro.md` | Reloj de 3 h, autoguardado, una entrega, rúbrica al entregar | `banco-finales.yml` + `rubricas.yml` |
| `fichas.md` | Recuperación activa con repetición espaciada por cajones | `banco-finales.yml` + `rubricas.yml` |
| `quiz.md` | Opción múltiple (admite varias correctas) | `ejercicios.yml`, `tipo: multiple` |
| `afirmaciones.md` | Detectá la afirmación falsa | `ejercicios.yml`, `tipo: falsa` |
| `diagramas.md` | Elegí el diagrama correcto | `ejercicios.yml`, sección `diagramas`; las opciones son los diagramas de `diagramas.yml` |

`quiz.md`, `afirmaciones.md` y `diagramas.md` comparten el mismo motor: una
consigna, N opciones, una o varias correctas y explicación por opción.

### Las animaciones (`web/public/escenas/`)

Usan **`motor-animaciones`** (el motor propio del usuario, v0.12.1): animaciones
deterministas, sin dependencias, con capa pedagógica. Se insertan en el markdown
de `docs/` como `<motor-leccion escena="nombre" paso-a-paso>`, y cada archivo de
`web/public/escenas/` registra su escena con `Motor.registrar`. El orden de carga
lo fija `ESCENAS` en `web/astro.config.mjs`: **el motor va antes que las
escenas**.

Al 11/12/2026 hay **7**, en el orden del plan de estudio:

| Escena | Ficha | Qué anima |
|---|---|---|
| `cache-correspondencias` | memoria-cache | Las 3 correspondencias, con el ejemplo de la fil. 42–55 (MP 2 GB, caché de 4 bloques) |
| `pic-dialogo` | interrupciones | Los 4 pasos del diálogo PIC↔CPU y los 3 registros |
| `es-tres-tecnicas` | entrada-salida **y** dma | Qué hace la CPU en cada una de las 3 técnicas |
| `cauce-nanomips` | segmentacion | Las 5 etapas, el solapamiento y el forwarding LW→SW |
| `superescalar-comparacion` | superescalares | Segmentada, supersegmentada y superescalar sobre el mismo cronograma (fil. 9, 10, 12, 18) |
| `flynn-taxonomia` | paralelismo | Las 4 estructuras funcionales de Flynn, una por una (fil. 7, 9, 12, 15) |
| `ventana-registros` | risc-cisc | Los 4 bancos y el solapamiento entre j y j+1 (fil. 32, 34) |
| `pila-subrutinas` | von-neumann-y-pila | PUSH/POP en i80x86, el intercambio AX↔CX de la fil. 84, Motorola y el CALL |

**`ESCENAS` en `web/astro.config.mjs` fija el orden de carga, y el motor va
primero.** Una escena que no esté en esa lista no se carga: `gen_videos.py`
lo chequea y avisa.

!!! warning "El motor valida las propiedades y la escena no dibuja nada"
    Una `caja` lleva `grosorBorde`, no `grosor` —`grosor` sí existe, pero en
    `flecha`—. Con una propiedad que no conoce, el motor **reemplaza el dibujo
    por un cartel de aviso** en vez de ignorarla. Si una escena nueva sale en
    blanco o con un triángulo amarillo, es esto: el cartel dice cuáles acepta.

**La regla número uno rige igual acá.** Cada escena arranca con un comentario
que dice de qué filmina sale cada número, y la cita va dentro del dibujo. Si un
dato no está en la fuente, no se anima.

!!! warning "SVG colapsa los espacios repetidos"
    `"IRR   0000 0001"` sale como `IRR00000001`. Usar un separador visible
    (`·`) y agrupar los bits de a 4.

### Los diagramas mnemotécnicos (`data/diagramas.yml`)

**Los 13 diagramas de PlantUML se reemplazaron el 11/12/2026** por HTML y CSS
propios.

!!! danger "Los PlantUML ya NO se muestran en ninguna parte del sitio"
    El último lugar donde sobrevivían era el ejercicio «elegí el diagrama
    correcto», y ahí eran el problema: una captura de 1000 px apretada en un
    tercio de pantalla, **ilegible en el celular**, y encima las tres
    opciones se parecían entre sí —cajas grises con texto chico—, que es lo
    contrario de lo que el ejercicio entrena. Desde el **11/12/2026** las
    opciones son **los diagramas del sitio**: `gen_practica.py` se los pide a
    `gen_diagramas.py` y los manda como HTML en el JSON del widget.

    Consecuencias, todas ya aplicadas:

    - **`render_puml.sh` no corre más en CI**, y con él se fueron del
      workflow **Java (Temurin 17) y Graphviz** —el paso de `apt-get` que una
      vez colgó el deploy 55 minutos—.
    - `gen_practica.py` ya **no valida que exista el `.puml`**: valida que el
      nombre esté en `data/diagramas.yml`.
    - Los `.puml` **quedan en el repo** sólo como rastro de dónde salió cada
      diagrama. No se renderizan ni se linkean. La cita de la filmina, que es
      la que importa para la regla número uno, está en `data/diagramas.yml`.
    - Java 8 en esta máquina y las 28 advertencias de `.svg` faltantes
      **dejaron de ser un problema**: no hay nada que renderizar.

Dos cosas los distinguen de los SVG viejos:

- **La forma ES la mnemotecnia.** La jerarquía de memoria es una **pirámide**
  que se ensancha hacia abajo; Flynn es una **cuadrícula 2 × 2** con los flujos
  de instrucciones en un eje y los de datos en el otro; el ciclo de instrucción
  es un **lazo** con los pasos numerados sobre un riel; el cauce es la
  **diagonal** de un cronograma. Las 6 formas son `piramide`, `cuadricula`,
  `ciclo`, `columnas`, `cauce` y `bloques`; un diagrama puede encadenar varias
  en `partes`.
- **El color es un solo número.** Cada nodo lleva `--h`, el tono en grados, y
  el CSS saca de ahí el borde, el fondo, la chapita y el riel con `hsl()`. No
  hay colores escritos a mano. El tono sale del **rol** cuando el rol
  significa algo (`ok` verde, `mal` rojo, `aviso` naranja) y de la **posición
  en una rampa** cuando no: la pirámide va de rojo a violeta como un mapa de
  calor, el ciclo recorre la rueda, las columnas se reparten tonos separados.
  Eso es lo que saca al diagrama de «cajas grises con texto adentro».
- **Las siglas cortas (≤ 7 caracteres) se repiten de fondo, gigantes y
  desvaídas.** `SISD`, `IRR`, `IMR`, `ISR`: es lo que los hace reconocibles
  sin leer. Lo decide `eco()` en el generador.
- **Las descripciones se esconden.** Cada nodo tiene un rótulo siempre visible
  y una descripción plegable. El botón «Esconder las descripciones» deja sólo
  los rótulos y convierte el diagrama en una autoevaluación. Se recuerda por
  diagrama en `localStorage` (`ac.diagramas`).

Cómo está armado:

| | Dónde |
|---|---|
| Contenido | `data/diagramas.yml` |
| Generador | `scripts/gen_diagramas.py` (idempotente, `--quitar`) |
| Plegado | `web/public/diagramas.js` |
| Estilos | la sección «Diagramas mnemotécnicos» de `web/src/styles/astro.css` |

#### La versión que dio la cátedra

Pedido el **11/12/2026**. Cada diagrama puede traer un segundo dibujo, plegado,
con la **forma que le dio la cátedra**. Los dos hacen falta y ninguno reemplaza
al otro: el mnemotécnico sirve para **acordarse**, el oficial para
**reconocer** —es la figura que el profesor dibujó en clase y la que va a
esperar ver en la hoja—.

!!! danger "NO es la imagen de la filmina: es un redibujo"
    Las fuentes son material de cátedra y **el repo es público**; `fuentes/`
    está en `.gitignore` justamente por eso. Así que no se publica ni un byte
    del PDF: cada oficial es un **SVG escrito a mano** con la misma estructura
    y los mismos rótulos. De paso se adapta al ancho y al tema oscuro, que una
    captura no hace. **Decisión del usuario, 11/12/2026**, sobre la alternativa
    de recortar las filminas.

| | Dónde |
|---|---|
| Los SVG | `docs/diagramas/oficiales/*.svg` — **versionados**, escritos a mano |
| Qué diagrama tiene cuál | la clave `oficial:` en `data/diagramas.yml` |
| Quien lo inyecta | `oficial_html()` en `scripts/gen_diagramas.py` |
| Estilos | la sección «Como lo dio la cátedra» de `astro.css` |

`validar()` **aborta** si un `oficial` apunta a un SVG que no está, o si le
falta `archivo`, `resumen` o `cita`.

!!! note "`reemplaza` ya no tiene que tener un `.puml`"
    Desde el **12/12/2026** `validar()` dejó de exigir que exista
    `docs/diagramas/<reemplaza>.puml`: los PlantUML no se renderizan ni se
    muestran en ninguna parte, así que un diagrama nuevo no tiene de dónde
    venir. El campo quedó como el **slug** del diagrama —la marca
    `<!-- diagrama:inicio ... -->` y la imagen que deja `--quitar`—, y lo
    único que se valida es que **no lo repitan dos diagramas**. Es la misma
    relajación que ya se le había hecho a `gen_practica.py`.

    **Para agregar un diagrama nuevo** alcanza con la entrada en el YAML y
    el par de marcas vacías en la ficha y en `docs/diagramas/index.md`: el
    generador las rellena.

Al 12/12/2026 hay **8**: cuatro de caché, dos de interrupciones y dos de E/S.

| Oficial | Filmina | Qué cambia respecto del mnemotécnico |
|---|---|---|
| `jerarquia-memoria.svg` | 07 clase7, fil. 11 | **No es una pirámide**: es un embudo que se abre del procesador hacia la cinta, con velocidad en ns y tamaño en bytes en dos filas debajo. La pirámide sale del *texto* de la fil. 8 |
| `correspondencias-cache.svg` | 07 clase7, fil. 43 | No compara campos de la dirección: muestra **el bloque 5 y adónde llega la flecha** — una línea en directa, las cuatro en asociativa, las dos del conjunto 1 en 2 vías |
| `ciclo-instruccion-interrupcion.svg` | 02 clase2, fil. 23 | Es un **flujo horizontal**, no un lazo. La PARADA cuelga de la ejecución, no del lazo; el «No» y la salida del GESTOR van al mismo lugar |
| `pic.svg` | 02 clase2, fil. 35 | La estructura **completa**: dos lados separados por el bus interno. Agrega **dónde están** los tres registros — el IRR recibe IR0..IR7, el IMR está atravesado debajo de los tres |
| `modulo-es.svg` | 03 clase3, fil. 12 | Lo que organiza la figura es **la línea de puntos**: interfaz al bus / interfaz a dispositivos. El óvalo marca los **recursos visibles a la CPU** |
| `dmac-en-el-bus.svg` | 03 clase3, fil. 44 | **Para las 3 técnicas la cátedra no da figura** (fil. 24–28 son texto). Lo que sí dibuja es dónde queda el DMAC: los cuatro cuelgan de los mismos tres buses |
| `cache-palabra-bloque.svg` | 07 clase7, fil. 16 | **Tres cajas en fila**: CPU · Cache · Main Memory. Lo que hay que reconocer es la **asimetría de las dos flechas** — `Word Transfer` a la izquierda, `Block Transfer` a la derecha |
| `cache-bloques-ranuras.svg` | 07 clase7, fil. 18 | La caché a la izquierda y la MP a la derecha, unidas por **una sola flecha**: el bloque `000–003` copiado en la ranura de la línea 0. Nombra las tres medidas: longitud de palabra, longitud de bloque (k palabras) y 2ᴺ − 1 |

!!! danger "Los dos de la fil. 16 y la fil. 18 los pidió el usuario mirando las filminas"
    El **12/12/2026**, estudiando caché, mandó capturas de esas dos
    filminas: *«a este tipo de diagramas me refería cuando te decía que
    sea explicativo y pedagógico»*. Son **las dos primeras figuras del
    tema** y el sitio no las tenía: la ficha contaba en texto lo que
    ellas dicen de un vistazo. Si aparece otra filmina así, va como
    oficial, no como párrafo.

!!! warning "Dos anchos, no uno"
    `of--ancha` (min-width 620 px) es para el dibujo que **no entra**
    en el celular y se desliza de costado. Su opuesto es
    **`of--angosta`** (max-width 430 px): un dibujo de pocas cajas
    lleva el viewBox angosto —si no, en 375 px la letra queda en 9 px—
    y sin techo ese mismo viewBox se estiraría al doble en escritorio.

!!! warning "`of-linea` es NARANJA: es el color de la caché"
    Para una fila que la filmina deja en blanco va **`of-cel`**, que
    es gris y sin relleno. Usando `of-linea` para las celdas vacías de
    la memoria principal, media MP salía teñida del color de la caché.

!!! warning "Lo que la cátedra marcó en rojo se dibuja en rojo"
    En varias filminas el profesor marcó a mano sobre la figura: los tres
    registros del PIC, los recursos visibles a la CPU, el DMAC, la fase que
    se agrega al ciclo. **Esa marca es contenido**: dice qué mirar, y la nota
    de cada diagrama aclara que es de la cátedra y no del sitio. Las clases
    son `of-marca` (óvalos y llamadas), `of-punteada` (la cruz del módulo de
    E/S) y `of-resalta` (el borde rojo de ISR/IRR/IMR).

!!! warning "El embudo se desliza, no se achica"
    Es ancho por naturaleza. Metido a la fuerza en 375 px la letra queda en
    5 px, así que lleva `of--ancha` (min-width 620 px) y el marco se desliza de
    costado, con un aviso que sólo aparece en pantalla angosta.

!!! warning "`of__nota` va en un `div`, no en un `p`"
    `rico()` emite párrafos, y un `<p>` dentro de otro es HTML inválido: el
    navegador lo parte y se pierde el estilo. Es lo mismo que ya hacía
    `dg__nota`.

#### «Armá el diagrama»: el modo de arrastrar

Pedido el 11/12/2026. Cada diagrama de 3 rótulos o más gana un tercer
botón: **borra los rótulos**, los tira mezclados en una bandeja y hay que
volver a ponerlos en su lugar. **No hay contenido nuevo** —son los mismos
nodos del YAML—, lo que cambia es que se recupera en vez de reconocerse,
que es lo que entrena un escrito.

| | Dónde |
|---|---|
| Comportamiento | `web/public/armar.js` |
| Estilos | la sección «Armá el diagrama» de `astro.css` |

`armar.js` se carga **después** de `diagramas.js`: se cuelga de la barra
`.dg__ctrl` que aquél crea.

!!! warning "Cuatro decisiones que no conviene deshacer"
    - **Tocar y tocar, no arrastrar.** Se lee desde el celular y arrastrar
      con el dedo pelea con el scroll. La interacción principal es tocar
      la ficha y después tocar el hueco; el arrastre HTML5 es un extra de
      escritorio.
    - **Se comparan TEXTOS, no posiciones.** Varios diagramas repiten un
      rótulo. Comparando por identidad de ficha, poner la «F» de una fila
      en la otra daría error sin estar mal.
    - **La chapita (`.dg__c`) se queda.** «SRAM · 1's–10's ns · KB–MB» es
      la pista con la que se reconstruye la pirámide; sin ella es adivinar.
    - **El eco gigante se esconde.** Es la marca de agua con la sigla:
      dejarla puesta es dar la respuesta en 3 rem de alto.

El HTML se **escribe dentro de la ficha**, entre `<!-- diagrama:inicio N -->` y
`<!-- diagrama:fin N -->`, igual que `gen_inline.py`. Sin JS el diagrama se ve
completo: el script sólo agrega los botones.

**La regla número uno rige igual.** El contenido no es nuevo: es el de los
`.puml`, que se escribieron leyendo las filminas y están citados. Lo único que
se agrega es el campo `mnemo`, que resume **la forma**, no el tema.

!!! danger "Tres trampas que ya costaron un rato"
    - **`:nth-of-type` cuenta hermanos del mismo ELEMENTO, no de la misma
      clase.** Como en la cuadrícula son todos `div`, los selectores de los
      ejes caían sobre las celdas equivocadas. Ahora la celda la fija el
      generador en el `style`.
    - **Una negrita no puede cruzar un salto de línea** si cada línea se
      convierte por separado. Los textos vienen cortados a 79 columnas, así
      que `rico()` junta las líneas seguidas antes de convertir, como manda
      markdown. Una línea en blanco abre párrafo; una línea que es toda código
      va sola, con los espacios respetados.
    - **`overflow: hidden` se come lo posicionado afuera.** Los números del
      ciclo van sobre el riel, fuera del nodo: hay que darles `overflow:
      visible`.
    - **Un rol que comparten TODOS los hermanos no distingue nada.** Las 4
      fases de la interrupción son las 4 `aviso` y salían las 4 del mismo
      naranja. Por eso `tonos()` abre en abanico las corridas de nodos con el
      mismo rol: siguen siendo la misma familia de color, pero se distinguen.
      Si la parte entera comparte el rol, el abanico se abre al doble. Y donde
      el rol no significaba nada —SMP/NUMA/Clusters eran los tres `ok`— se
      sacó del YAML, que es donde estaba el error.

!!! danger "El margen de hermanos de Starlight se cuela en TODO componente propio"
    Starlight le pone `margin-top: 1rem` a **todo hermano menos al primero**
    dentro de `.sl-markdown-content` (la regla `* + *`). Para párrafos y
    listas está bien; adentro de un componente propio es un desastre
    silencioso, porque **el primer hijo queda 16 px más arriba que sus
    hermanos** y, en un flex, además más alto —se estira para llenar la
    fila—. Detectado el **12/12/2026**:

    - la **primera pestaña** salía 16 px más alta que las otras dos;
    - la **primera columna** de los diagramas arrancaba 16 px más arriba
      —se ve como «la primera columna sale más alta»—, y lo mismo el primer
      escalón de la pirámide;
    - las barras de botones de los diagramas, del audio y del video.

    La corrección es una lista de selectores en la sección «El margen de
    hermanos de Starlight NO va dentro de los componentes» de `astro.css`.
    El espaciado de esos contenedores lo da `gap`, así que resetear el
    margen es lo correcto. **Va con selector de clase a propósito**: la
    regla de Starlight usa `:where()` y tiene especificidad 0, así que una
    clase le gana sin depender del orden de los archivos.

    **Un componente nuevo con `display:flex` o `grid` hay que agregarlo a
    esa lista.** Para encontrarlos: recorrer los contenedores flex/grid
    dentro de `.sl-markdown-content` y marcar los que tengan hijos **lado a
    lado** con `margin-top` distinto. Ojo con los falsos positivos: varios
    checkbox llevan 2–4 px de ajuste a propósito, para alinearse con la
    primera línea del texto.

!!! warning "Nunca dejar una línea en blanco dentro del HTML generado"
    El procesador de markdown vuelve a modo markdown y mete `<p>` en el medio.
    Por eso `diagrama_html()` devuelve **todo en una sola línea**.

### La misión (`docs/mision.md`) — la página que se sigue día a día

Agregada el **12/12/2026**, cuando aparecieron **otros dos compromisos en la
misma semana del final**: la exposición de Proyecto de Software (martes 15 a
la mañana, el sistema de viandas del hospital) y el **parcial de Redes y
Comunicaciones el mismo miércoles 16 a las 18:00**, ocho horas después del
final de Arquitectura. Y caché, el único tema que aparece en los 12 finales
relevados, todavía estaba sin hacer.

!!! danger "`plan.md` ya NO es la página operativa"
    `plan.md` reparte los días **como si el final fuera lo único de esa
    semana**, así que reparte horas que no existen. Sigue siendo correcto su
    **reparto por bloques y el peso de cada tema**, que es de donde la misión
    saca el orden, y por eso no se borró: tiene un aviso arriba que manda a
    la misión. **Un plan que miente se abandona el primer día que no se
    cumple.**

| | Dónde |
|---|---|
| Horarios y días (criterio) | `data/mision.yml` |
| «Lo mínimo» de cada tema | **se LEE de `data/rubricas.yml`**, no se escribe |
| Orden y recorte | **se CALCULA de `data/banco-finales.yml`** |
| Generador | `scripts/gen_mision.py` |
| Comportamiento | `web/public/mision.js` (clave `ac.mision`) |
| Estilos | la sección «La misión» de `astro.css` |

Qué trae por tema: cuánto vale (incisos esperados y en cuántos de los 12
finales aparece), los atajos (ficha, audio con los minutos, video, camino),
**el enunciado textual que más veces cayó**, y **lo mínimo que tenés que
poder escribir** como checklist que se tilda y **se puede tapar para
recitar**.

!!! warning "«Lo mínimo» tiene que ser la rúbrica DEL enunciado que se muestra"
    La primera versión elegía la rúbrica de mayor cobertura y el enunciado
    más repetido **por separado**, y en caché quedaba el enunciado de las
    correspondencias arriba del checklist de reemplazo y escritura. Ahora
    `rubrica_principal()` recibe el id del enunciado estrella y gana la
    rúbrica que lo cubre; los 11 temas quedan coherentes.

!!! warning "La barra de progreso NO cuenta las rúbricas secundarias"
    Un tema tiene entre 2 y 7 rúbricas: en total son **279 claves**, de las
    que «lo mínimo» son **99**. Metiendo las otras 180 en el denominador,
    terminar un tema entero movía la barra un 3 % y el contador dejaba de
    motivar, que es para lo único que está. Las secundarias van plegadas,
    ordenadas por cobertura, y suman aparte («+N de yapa»).

!!! danger "La regla número uno rige igual"
    `data/mision.yml` **no tiene contenido conceptual**: tiene horarios, que
    son criterio y están declarados como tal. Lo único conceptual del archivo
    es la sección `cadena` —cómo se encadenan los temas— y **cada eslabón
    lleva su cita de filmina**, porque son relaciones que la propia cátedra
    establece, casi siempre porque una clase arranca retomando la anterior.

### Los 3 simuladores (`docs/simuladores.md`)

Página escrita a mano, agregada el **11/12/2026**. La cursada usa **tres**
simuladores y los enunciados viejos nombran uno donde los nuevos nombran otro:

| Simulador | Dónde | Qué modela |
|---|---|---|
| **MSX88** | las teorías (clase 1, clase 2 y su anexo) | una versión simplificada del i8088 |
| **VonSim** | las prácticas 2 y 3 | la misma máquina, con PIC, PIO, Handshake y dispositivos |
| **WinMIPS64** | la práctica 4 y el anexo de la clase 6 | un MIPS64, **RISC** |

La cobertura ya existía repartida en 7 fichas; lo que faltaba era un lugar
donde estuviera junto «cuál es cuál». La página no agrega contenido: junta lo
que ya estaba citado y suma las fil. 68–71 de la clase 1 (el repertorio del
MSX88 y sus reglas de operandos) y los dispositivos de VonSim de la práctica 2.

!!! danger "La cátedra llama RISC al WinMIPS64, pero NO llama CISC al 80x86"
    El objetivo de la práctica 4 dice textual *«procesadores con sets reducidos
    de instrucciones (RISC)»*. En cambio **la clase 6 nunca nombra al 8086 ni
    al 80x86**: su apartado «Procesadores CISC» hace el estudio de uso de
    instrucciones **sobre VAX, PDP-11 y MC68000**. Decirle «el CISC» al
    MSX88/VonSim es la abreviatura de todo el mundo, pero **no sale de las
    filminas** y la página lo dice.

!!! note "El emparejamiento del ejercicio 2 de la práctica 4 no se transcribió"
    El ejercicio se llama literalmente «VonSim vs WinMIPS64» y es lo más cerca
    que está la cátedra de comparar las dos máquinas. **Las correspondencias
    están dibujadas con flechas en el PDF**, no escritas, así que no se pueden
    extraer como texto: reconstruirlas a ojo sería inventarlas. Está marcado
    con un TODO en la página.

### El mapa de lectura de Stallings (`data/stallings.yml`)

El libro es el **texto base declarado por la cátedra** y es donde se defiende
una respuesta, pero son 800 páginas. `gen_stallings.py` escribe
`docs/stallings.md` y un bloque plegado al final de cada ficha diciendo **qué
capítulo y qué páginas cubren ese tema**, con la página impresa.

!!! danger "Esto NO cambia la jerarquía de fuentes"
    Las fichas siguen escritas **desde las filminas**. El mapa no transcribe
    ni resume una sola línea del libro: emite números de capítulo, títulos de
    sección tal como los trae el índice del propio libro, y páginas. La
    regla número uno rige igual.

!!! warning "Las páginas son las IMPRESAS, no las del PDF"
    El desfase es **22**: la impresa 80 es la 102 del PDF. Está verificado
    contra el encabezado de cada página, que trae el número impreso.
    `validar()` **aborta** si una sección cae fuera del rango de páginas de
    su capítulo, que es como se cuela una página del PDF por una impresa.

    Para reextraer: `pdftotext -layout -enc UTF-8`. **El `-enc UTF-8` no es
    opcional**: sin él se rompen las palabras con tilde y las búsquedas dan
    falsos negativos.

### El audiolibro (`scripts/gen_audio.py`)

Las 11 fichas leídas en voz alta, **3 h 22 min**, para escuchar yendo a la
facultad. Agregado el 11/12/2026.

La voz es **Piper** con `es_AR-daniela-high`, la misma que usa
`motor-animaciones` para narrar los videos. Corre en la máquina: **no manda el
texto a ningún servidor y no cuesta nada**. Hace falta `pip install piper-tts`
y la voz en `%LOCALAPPDATA%\motor-animaciones\voces\` (o apuntar `VOZ_PIPER`
al `.onnx`). Para el MP3 usa el ffmpeg de `../motor-animaciones/node_modules/`
o el del PATH.

**Es la ficha leída, no un resumen.** No se reescribe ni se condensa: eso sería
contenido inventado con otro nombre. Lo único que se toca son unas pocas
sustituciones de **pronunciación** (`E/S` → «entrada salida», `n.º` →
«número»), que están en la constante `PRONUNCIACION` y no cambian lo que dice.

Lo que no se puede decir en voz alta se saltea, pero **numerado**: el audio
dice «**ver la tabla 3 en el anexo**» y debajo del reproductor queda el
**anexo**, con qué columnas tiene cada tabla y en qué sección está. Antes
decía «acá va una tabla» a secas y, con diez tablas por ficha, escuchando no
había forma de saber a cuál mandaba. Los **widgets de práctica** y los **pies
de fuente** se saltean sin más; los **diagramas sí se narran**, desde
`data/diagramas.yml`.

!!! danger "Dos trampas de la narración que ya se escucharon"
    - **Una negrita no puede cruzar un salto de línea.** Las fichas vienen
      cortadas a 79 columnas, así que un ítem de lista largo ocupa dos
      líneas. Emitiendo cada línea por separado, «un `**`pedido de /
      interrupción`**`» se leía como DOS frases y encima con los asteriscos
      adentro, porque una negrita partida al medio ya no matchea. Ahora un
      ítem **abre un párrafo** y sus líneas de continuación se le pegan. Es
      la misma trampa que en `rico()` de `gen_diagramas.py`.
    - **El anexo se LEE, así que no pasa por `PRONUNCIACION`.** Hay dos
      limpiezas: `sin_marcado()` saca el marcado y nada más (es lo que va al
      anexo) y `limpiar_linea()` además aplica la pronunciación (es lo que va
      a la voz). Mezclarlas deja «IPL» escrito «i pe ele» en la página.

**Las fórmulas también van al anexo.** Una línea como `ttotal = tcpu +
tmem_inst + tmem_datos` leída de corrido es una palabra inventada atrás
de otra. El criterio de `es_formula()` es **a propósito estrecho**, porque
equivocarse para el lado de la fórmula **silencia contenido**: tiene que
llevar un `=`, algún número u operador, ser corta, no terminar en dos
puntos, y —sobre todo— **no tener ninguna palabra de enlace** del
castellano. Eso último es lo que salva las oraciones que de paso llevan
un `=`, como «Es decir: 1 instrucción = 1 ciclo de reloj». Un `=` que
sobrevive se dice «igual a», y lo mismo `>` («más de»), `^m^` («elevado
a m») y `log₂` («logaritmo en base 2 de»): se **leen**, no se
interpretan.

!!! warning "El chequeo de fórmula NO va dentro de un ítem de lista"
    Un ítem largo viene partido en dos líneas y la primera no es el ítem
    entero. Chequeando ahí, `- **CPI = 1** (ciclos de reloj) y cachés…`
    se mandaba al anexo y la continuación desaparecía del audio.

**Las siglas se deletrean en castellano.** Piper lee «CPU» como «cupú» y
«PSW» directamente no lo dice. En `PRONUNCIACION` van escritas letra por
letra —`CPU` → «ce pe u»— y el orden de la lista importa: lo más largo
primero (`DMAC` antes que `DMA`, `GHz` antes que `Hz`) y las siglas antes que
los símbolos, porque una barra convertida rompe `MB/s`. Las que **sí** se
dicen como palabra —PIC, RISC, CISC, NUMA, MESI, SIMD, MIPS— no están en la
lista a propósito.

| | Dónde |
|---|---|
| MP3, capítulos y hash | `web/public/audio/<slug>.{mp3,json,sha}` — **versionados** |
| Reproductor | `web/public/audio.js` + la sección «Audiolibro» de `astro.css` |
| Página con todo junto | `docs/audio.md` — **generada**, no editar |

Detalles que conviene no deshacer:

- **El modelo se carga una sola vez** para los 11 temas: pesa 114 MB y tarda
  varios segundos. Cargarlo por segmento multiplicaría por diez el tiempo.
- **Cada segmento se sintetiza aparte** aunque todo vaya a un solo WAV: es la
  única forma de saber en qué segundo arranca cada sección, que es lo que hace
  posible el salto por capítulo.
- **El `.sha` evita regenerar al pedo.** Una corrida completa son ~40 min.
  **La firma es sólo lo que se DICE**, no el anexo: su numeración ya viaja
  dentro de los segmentos («ver la tabla 3 en el anexo»), y las columnas y
  la sección son texto impreso que no cambia un segundo de audio.
  Metiéndolos en la firma, retocar un título obligaba a resintetizar 3 h 30.
  **Si cambiás el texto hablado de un tema, el `.sha` de los otros diez
  sigue valiendo:** regenerá sólo ése con `--tema <slug>`.
- **El anexo enlaza con la tabla de verdad, y el id lo pone el JS.** Cada
  entrada es un link. El `id` al que apunta **no se escribe en la ficha**:
  `audio.js` lo pone al cargar, buscando cada cosa **por su contenido** —los
  encabezados de la tabla, el texto de la fórmula—. Por posición no sirve: el
  cronograma del cauce es un diagrama dibujado como `<table>`, que el audio
  saltea y el navegador cuenta igual, así que en `segmentacion` y
  `soluciones-segmentacion` la numeración corre una. Varias fórmulas seguidas
  son **un solo `<p>`** del blockquote y comparten ancla, que es donde están.
  En `/audio/` el link cruza a la ficha, y el salto se repite una vez puestos
  los id porque el navegador ya intentó ir al hash antes de que existieran.
- El reproductor **retoma en el primer `play`, no al cargar**: con
  `preload="none"` el navegador todavía no sabe la duración y fijar
  `currentTime` antes de tener metadata se ignora sin avisar.
- Los MP3 son **32 kbps mono**: ~48 MB en total. A más bitrate el repo se va de
  escala sin que una voz sintética suene mejor.

### Los videos (`scripts/gen_videos.py`)

Las mismas animaciones de las fichas, **grabadas y narradas**, para mirar
sin tocar nada. Agregado el 11/12/2026.

Cómo funciona: el generador escribe una **página suelta por escena** en
`web/public/video/<escena>.html` —con el atributo `video`, que hace que
las preguntas no pausen— y después corre
`node herramientas/video.js` de `motor-animaciones`, que la graba cuadro
por cuadro y narra con Piper. Salen el `.mp4`, el `.srt`, el `.vtt` y un
`.descripcion.txt` con los capítulos. Con eso, `pagina()` escribe
`docs/video.md`.

| | Dónde |
|---|---|
| Páginas de render, mp4, subtítulos | `web/public/video/` — **versionados** (menos `.voz/`) |
| Saltos por capítulo | `web/public/video.js` + la sección «Los videos» de `astro.css` |
| Página con todo junto | `docs/video.md` — **generada**, no editar |

!!! danger "El render necesita el dev server andando"
    `video.js` de `motor-animaciones` carga la página por **HTTP**, no por
    `file://`: con una ruta absoluta le pone `http://localhost:4173/`
    adelante y falla con `ERR_CONNECTION_REFUSED`. Por eso se le pasa
    `--base http://localhost:4321/final-arquitectura-de-computadoras` y un
    `--url` **relativo**. Levantá Astro antes (`.claude/launch.json` tiene
    la configuración `astro`).

!!! warning "Sólo se narran los `subtitulo`"
    Un `nota` dibujado en la escena **no se lee**, y una `pregunta`
    tampoco. La primera versión del video de superescalares narraba 3 de
    9 pasos por esto: se veía el remate escrito y no se escuchaba nada.
    La regla es que **cada conclusión va como `subtitulo`** y el `nota`
    dibujado queda como refuerzo, no como único portador.

!!! warning "`.voz/` está en `.gitignore`"
    Son los WAV por frase que deja la narración. Pesan más que los propios
    videos y se regeneran solos.

### Las barras laterales se pueden achicar

Portado del sitio de Pensamiento Computacional
(`public/sidebars-resizable.js`), con los nombres de este proyecto:
`web/public/barras.js` y el prefijo `ac-`. Se arrastra la manija sobre el borde
interno de cada barra; doble clic la esconde; ←/→ con la manija enfocada
ajustan; el botón ↺ restablece. Se recuerda en `localStorage` bajo
`ac.barras`.

En el celular Starlight no muestra las barras como columnas fijas, así que las
manijas quedan ocultas por media query: **esto es de escritorio y no puede
estorbar en el teléfono**, que es donde se lee.

!!! danger "NO editar `web/public/practica.js`: lo pisa `a_astro.py`"
    El conversor **copia** `docs/assets/javascripts/practica.js` encima en
    cada corrida. Una edición hecha del lado de `web/public/` sobrevive hasta
    el siguiente `python scripts/a_astro.py` y desaparece sin avisar: el
    build pasa, el sitio queda con la versión vieja y no hay error en ningún
    lado. Lo mismo vale para `practica.css`. **Editar siempre en `docs/`.**

!!! warning "Al achicar una barra, el contenido se ENSANCHA"
    Starlight le pone al contenido `max-width: var(--sl-content-width)` y,
    cuando hay índice a la derecha, `margin-inline-start: auto`. Con eso el
    texto quedaba pegado al índice y todo lo que liberaba la barra se juntaba
    del lado izquierdo como un hueco: **achicar una barra corría el texto en
    vez de ensancharlo**, o sea lo contrario de para qué están las manijas.
    Corregido el **11/12/2026**: de `72rem` para arriba el contenido ocupa lo
    que el panel le da. Para leer con la columna más angosta ahora se
    ensancha una barra, que es una acción con sentido.

!!! warning "La manija derecha hay que reubicarla cuando el layout se asienta"
    El índice de la derecha toma su ancho DESPUÉS de que corre el script:
    hasta entonces mide 0 y su borde izquierdo coincide con el de la
    navegación, así que **las dos manijas quedaban una encima de la otra** y
    parecía que la derecha no existía. Con temporizadores fijos no alcanza
    (depende de la máquina): va un `ResizeObserver` sobre las dos barras y el
    encabezado.

!!! warning "Starlight reusa `--sl-sidebar-width` para el índice derecho"
    Da por sentado que las dos barras miden igual. Al achicar la navegación,
    el ancho interno del índice se calculaba como `0 - 2*pad` y el texto salía
    de a una letra. Por eso `.right-sidebar .sl-container` se ata a
    `--ac-der-w`.

### El encabezado se puede esconder

También portado del sitio de Pensamiento Computacional
(`public/header-plegable.js`): `web/public/encabezado.js`, clave
`ac.encabezado`, atajo **Shift + E**, botón redondo abajo a la derecha. Acá el
para qué es otro: no es dar clase, es **ganar alto en el celular**, donde el
encabezado y la barra «En esta página» se comen unos 100 px.

No hay ni una posición escrita a mano: Starlight calcula todo el layout desde
`--sl-nav-height` y `--sl-mobile-toc-height`, así que poniéndolas en cero y
escondiendo las dos barras sube todo solo.

!!! danger "El script del encabezado va SIN `defer` y PRIMERO"
    Es el único de los cinco que no lleva `defer`. Aplica el estado guardado
    **antes de que el navegador pinte**; con `defer` se ve el encabezado
    aparecer y desaparecer en cada carga. Es el mismo truco con el que
    Starlight evita el parpadeo del tema oscuro. El resto del script sí va
    aparte y diferido.

    Con el encabezado plegado en el celular, **ese botón es el único camino
    de vuelta al menú ☰**: no esconderlo nunca.

### El camino (`practica/camino.md`)

Es la **puerta de entrada** de la práctica y de la portada. No agrega contenido:
reparte los **150 ejercicios que ya existían** —incluidos los 45 checkpoints
inline, que hasta entonces sólo se veían leyendo la ficha— en **11 unidades y 30
lecciones** de 4 o 5 ejercicios. Clave de `localStorage`: `ac.practica.camino`.

Decisiones que conviene no deshacer sin leer esto:

- **El reparto en lecciones se calcula en Python y viaja explícito** en el JSON
  (`unidades[].lecciones` es una lista de listas). La primera versión lo hacía en
  el JS repartiendo por salto sobre un pool intercalado por tipo, y se degradaba
  justo en el caso más común: **cuando la cantidad de lecciones coincide con la
  cantidad de tipos disponibles, el salto cae siempre sobre el mismo tipo** y una
  lección salía entera de chips.
- **Los corazones son POR LECCIÓN (3), no una reserva global.** Bloquear el
  acceso al material para generar impaciencia es una mecánica de negocio, no de
  aprendizaje. Perder los 3 devuelve al camino con **la ficha como botón
  principal**, no con «reintentar»: tres errores seguidos significan que falta
  leer.
- **Al cumplir la meta diaria, el camino deja de pedir lecciones** y manda a
  escribir. Es la regla número uno aplicada a la gamificación: el final se
  aprueba redactando, no reconociendo.
- **El historial por ejercicio se persiste en cada respuesta**, no al terminar la
  lección. Si sólo se guardara al final, una lección perdida por corazones no
  dejaría rastro, **y son justamente sus ejercicios los que el repaso tiene que
  traer**. Ya pasó, ya está corregido.
- Las unidades se **desbloquean** con una corona de la anterior, pero cada unidad
  trabada ofrece **«ya lo sé, tomame prueba»** (5 ejercicios, 4 para aprobar).
  Nadie tiene que poder quedar encerrado.
- Una unidad en oro **se raja a los 7 días** y pide repaso: es el gancho de
  repetición espaciada.
- El nodo **«Repaso de lo que más fallás»**, al final del sendero, arma una
  lección con los 5 ejercicios de peor tasa de acierto de todo el camino.

### Cómo se cruzan los incisos con las rúbricas

Los incisos de los simulacros **son** las preguntas del banco: salen de los
mismos archivos. `gen_practica.py` los cruza por **Jaccard sobre el vocabulario**
(palabras de más de 3 letras, umbral 0,5) y así ofrece al corregir **la rúbrica
del enunciado concreto** en vez de las 5 del tema. Cobertura actual: **92 de 98
incisos**. Los que no matchean caen a las del tema, con un aviso.

### REGLA NÚMERO UNO aplicada a los ejercicios

**Un distractor inventado es contenido inventado, y es peor que en una ficha**,
porque se lee como un error *ya verificado*.

- ✅ **Recombinar la fuente.** El distractor es una afirmación que la teoría
  **sí hace**, puesta donde no corresponde: el `ISR` ofrecido donde va el `IRR`,
  la ventaja de `write-through` atribuida a `write-back`, los campos de la
  correspondencia directa ofrecidos como respuesta sobre la asociativa. Todo el
  material existe en las fuentes; lo único que se arma es el cruce.
- ❌ **Fabricar.** Números que la cátedra no dio, mecanismos que no describió,
  "consecuencias lógicas" deducidas por criterio propio.

**Por eso no hay ejercicios de cálculo.** Se relevaron las 11 fichas buscando
CPI, speedup, tasa de aciertos y ancho de banda: **sólo `memoria-cache` (tiempo
de acceso medio), `buses` (anchos de banda de los chipsets) y `entrada-salida`
(impresora/disco) traen cálculo desarrollado**. `segmentacion` no tiene ni una
fórmula de speedup, y `paralelismo`, `risc-cisc` y `dma` no tienen ningún
cálculo. Inventar los números sería exactamente lo que el proyecto no hace.

En `rubricas.yml`, el campo `extension` **es lo único orientativo**: es criterio
de estudio (cuánto escribiría un alumno para aprobar ese punto), no sale de las
fuentes. Los `claves` y la `fuente` sí.

---

## Estructura fija de una ficha de tema

Las 11 páginas de `docs/temas/` llevan **siempre** estas 7 secciones, en este
orden, aunque alguna quede vacía con TODO:

1. Definición
2. Desarrollo (mecanismo / estructura / clasificación)
3. Diagrama (PlantUML, si aplica)
4. Ventajas y desventajas o comparaciones
5. Ejemplo del curso
6. Preguntas de final sobre este tema (link a `../finales/temas/<slug>.md`)
7. Fuentes citadas

---

## Estado actual

- **Tarea 1 — Scaffold.** Hecha. MkDocs Material mobile-first, dark toggle,
  búsqueda en español, CI a GH Pages, pre-render de PlantUML.
  Pendiente: `site_url` en `mkdocs.yml` está vacío, completar con la URL real.
- **Tarea 2 — Banco de finales.** Hecha. 44 preguntas canónicas, 86 variantes,
  12 simulacros.
- **Tarea 3 — Fichas por tema.** Hecha. Las 11 páginas escritas desde las teorías,
  ~39.500 palabras. Quedan **4 TODO**, todos por ausencia real en las fuentes
  (SCSI, temporización asíncrona, Core i7, ejemplo numérico de DMA).
  **La sección "Diagrama" de cada ficha está vacía a propósito**, con un comentario
  HTML que dice qué diagrama va y de qué filminas sale: se completa en la Tarea 4.
- **Tarea 4 — Diagramas PlantUML.** Hecha. **13 diagramas** en `docs/diagramas/`
  (los 9 pedidos + 4 extras), insertados en la sección "Diagrama" de cada ficha y
  reunidos en `docs/diagramas/index.md`.
- **Tarea 5 — CLAUDE.md.** Hecha (este archivo).
- **Tarea 6 — Práctica interactiva.** Hecha. 6 formatos en `docs/practica/`:
  **35 rúbricas con 279 puntos de checklist** (44/44 fichas y 92/98 incisos de
  simulacro reciben la rúbrica de su enunciado), **44 preguntas de quiz**,
  **14 afirmaciones falsas** y **13 ejercicios de diagramas**. Los 11 temas
  quedan cubiertos en los tres formatos.

  Los ítems del quiz de la segunda tanda se escribieron **leyendo las filminas**,
  no las fichas. Se verificó primero que **la página del PDF sea el número de
  filmina** —está impreso en cada diapositiva— así que las citas del sitio son
  correctas.
- **Tarea 7 — Libro interactivo y plan mensual.** Hecha (18/8/2026), ampliada el
  25/8/2026 a **36 checkpoints con 45 preguntas**, **50 de quiz**, **17
  afirmaciones falsas** y **17 ejercicios de chips**.
  Los checkpoints se inyectan dentro de las 11 fichas con
  `gen_inline.py`, que es **idempotente** y tiene `--quitar` como inverso exacto.
  El plan pasó a **4 bloques semanales con fechas relativas** a `meta.final`.
  `site_url` dejó de estar vacío.
- **11/12/2026 — audiolibro, videos y el modo de arrastrar.** El audiolibro
  se corrigió entero: las siglas se deletrean, los ítems de lista partidos a
  79 columnas dejaron de leerse como dos frases con los asteriscos adentro, y
  las tablas van numeradas con su anexo. Se grabaron los **8 videos** de las
  escenas. Los diagramas ganaron el botón **«Armá el diagrama»**. El quiz
  llegó a **58 ítems** (RISC y DMA pasaron de 3 a 7 cada uno).
- **Tarea 8 — El camino.** Hecha (28/8/2026). La práctica entera repartida en
  **11 unidades y 30 lecciones** con corazones, XP, meta diaria, racha con
  protectores, coronas y decaimiento del oro. Es la nueva puerta de entrada
  desde la portada. Ver «El camino» más arriba.
- **TODOs.** `docs/todos.md` lista los huecos que quedan. Al 25/8/2026 son **3**:
  Core i7 (sin fuente posible), ejemplo numérico de DMA (Stallings lo trae como
  problema sin resolución) y el diagrama de la pila con base y límite.

### Backlog que sigue abierto

1. **Los TODOs de contenido, ya con Stallings en el repo (25/8/2026).**
   El libro llegó y se verificó qué puede cerrar cada uno. **Ojo: la primera
   búsqueda dio falsos negativos porque `pdftotext` sin `-enc UTF-8` rompe las
   palabras con tilde.** Extraer siempre con `pdftotext -layout -enc UTF-8`.

   **Ojo con las páginas:** la nota vieja citaba SCSI en «p. 102», que era la
   **página del PDF**, no la impresa. La convención del sitio es citar por
   **página impresa**: SCSI está en la **p. 80** (PDF 102) y la comparación con
   FireWire en la **p. 260** (PDF 282).

   | TODO | En Stallings 7ª ed. | Veredicto |
   |---|---|---|
   | Temporización asíncrona | pp. 105–107, con texto y figuras 3.19/3.20 | **CERRADO** (25/8/2026), en `buses.md` |
   | SCSI | p. 80 lo define en una línea; p. 260 lo compara con FireWire | **CERRADO PARCIALMENTE** (25/8/2026): hay sección propia en `buses.md` con la definición y el cuadro paralelo/serie. **Protocolo y arbitraje siguen sin fuente** |
   | Intel Core i7 | **0 menciones** | **Imposible**: el libro es de 2006 y el i7 salió en 2008 |
   | Ejemplo numérico de DMA | Problemas 7.12 y 7.13 (pp. 270–273), **sin resolución** | Sirve como **ejercicio**, no como ejemplo resuelto. Resolverlo y publicarlo sería fabricar |
   | Modos de direccionamiento (clase 1) | Cap. 11, pp. 408–415: Figura 11.1, Tabla 11.1 y el desarrollo de cada modo | **CERRADO** (25/8/2026): las fil. 59–62 son sólo esquemas sin texto, así que el desarrollo salió del libro, señalado |
2. **`modulo-es.svg` mide 1004 px de ancho**, por encima del objetivo de ≤900 px.
   Se ve, pero con el texto más chico que el resto en el celular.
3. **Java 8** impide renderizar PlantUML en local (hace falta 11+). En CI corre
   Temurin 17, así que el sitio publicado está bien.

### Verificación de los ejercicios

`gen_practica.py` **valida y aborta con exit 1** ante: índices de `correctas`
fuera de rango o repetidos, ids duplicados, temas inexistentes, opciones sin
explicación, ítems sin cita de fuente, `tipo: falsa` con más de una correcta,
diagramas que apunten a un `.puml` inexistente y `aplica_a` que apunte fuera del
banco.

**Un índice de correcta mal puesto no rompe el build pero enseña un error como
si estuviera verificado.** Por eso el chequeo frena la generación en vez de
avisar. Los 6 modos de fallo están probados.

Prueba de humo end-to-end: contestar el quiz entero con las respuestas
declaradas en el YAML da **44/44** y las afirmaciones **14/14**.

### Lo próximo, si hay tiempo

1. **El ejemplo MSX88 de la clase 1** (fil. 128–129) es lo único que queda sin
   explotar de ese mazo. Es una corrida del simulador, así que rinde poco para un
   final escrito.
2. Más ítems de quiz donde la cobertura sigue fina: **RISC vs CISC y DMA** tienen
   4 y 4. Buses y von Neumann ya quedaron en 5 y 12.
3. **Dibujar los esquemas de los modos de direccionamiento** (fil. 59–62). Son
   diagramas de cátedra, así que tienen fuente; hoy están descritos en texto.

### Herramienta para leer las fuentes

`pdftotext -layout` (viene con Git Bash en `/mingw64/bin`) extrae las teorías
con `\f` entre filminas. Para ubicar un tema rápido, grepear el texto extraído
por palabra clave devuelve el número de filmina directamente.

!!! danger "PlantUML necesita Graphviz, y sin él NO falla"
    Todos los diagramas menos `ciclo-instruccion-interrupcion` necesitan
    **Graphviz (`dot`)**. Si falta, PlantUML **no devuelve error**: genera un SVG
    válido con el mensaje *"Cannot find Graphviz"* dibujado adentro y termina con
    exit 0. El build pasa, el deploy pasa, y el sitio publica los diagramas
    ilegibles. **Ya pasó: se publicaron 12 de 13 rotos.**

    Por eso `render_puml.sh` ahora **inspecciona el contenido de los SVG
    generados y aborta** si encuentra el mensaje de error. Verificar que un
    archivo exista y devuelva HTTP 200 no alcanza — hay que mirar qué tiene
    adentro.

    En CI se instala con `apt-get install graphviz`, en un paso propio del
    workflow.

!!! warning "Java 8 no puede renderizar los diagramas en esta máquina"
    `scripts/render_puml.sh` baja PlantUML 1.2026.6, que necesita **Java 11+**.
    Con el Java 8 instalado tira `UnsupportedClassVersionError`. **No afecta al
    sitio publicado**: el workflow usa Temurin 17. En local significa que las
    miniaturas de `practica/diagramas.md` no se ven y que
    `mkdocs build --strict` aborta por los 28 links a `.svg`.

!!! danger "El repo es público"
    `https://github.com/MaxiNunez24/final-arquitectura-de-computadoras`. Las
    fuentes son material de cátedra: `fuentes/` y `*.zip` están en `.gitignore` y
    **tienen que seguir ahí**. Para migrar las fuentes entre máquinas, copiar la
    carpeta directamente; no hace falta git.

### Convenciones de los diagramas

- **Todos comparten `docs/diagramas/_estilo.iuml`**, que se incluye con
  `!include _estilo.iuml`. El renderizador sólo toma `*.puml`, así que el `.iuml`
  no genera SVG propio.
- **Mobile-first: angostos y altos.** Objetivo **≤ 900 px de ancho**. El CSS los
  escala al 100 % del ancho de la columna, así que un diagrama de 1600 px queda
  ilegible en el celular. Varios originales de la cátedra son horizontales
  (taxonomía de Flynn, las 3 correspondencias de caché, las 3 técnicas de E/S):
  **se apilaron en vertical a propósito**, con una nota en la ficha cuando el
  cambio de forma es notorio.
- **Para forzar el apilado vertical de bloques hermanos**, los enlaces
  `-down[hidden]->` tienen que ir **entre elementos concretos, no entre los
  contenedores**: entre contenedores Graphviz los sigue poniendo lado a lado.
- **No usar `skinparam padding`:** mete un banner de warning dentro del SVG.
- Cada `.puml` arranca con un **comentario que cita la filmina de origen**.

### Diagramas pedidos (Tarea 4)

Basarse en los diagramas **que aparecen en las teorías**. Si en la teoría no hay
diagrama de algo, no inventarlo: dejarlo como TODO.

Los 9 pedidos, con la filmina de la que sale cada uno (relevado en la Tarea 3; cada
ficha tiene el mismo dato en un comentario HTML dentro de su sección "Diagrama"):

| Diagrama | Fuente | Ficha destino |
|---|---|---|
| ciclo de instrucción con fase de interrupción | `02 Arq clase2`, fil. 22–23, 25 | `interrupciones` |
| PIC 8259 | `02 Arq clase2`, fil. 33, 35, 43 | `interrupciones` |
| estructura interna del módulo de E/S | `03 Arq clase3`, fil. 12 | `entrada-salida` |
| comparación de las tres técnicas de gestión de E/S | `03 Arq clase3`, fil. 24–28, 44 | `entrada-salida`, `dma` |
| jerarquía de memoria | `07 Arq clase7`, fil. 8, 11 | `memoria-cache` |
| las tres correspondencias de caché | `07 Arq clase7`, fil. 43, 44–45, 48–49, 52–53 | `memoria-cache` |
| **cauce de 5 etapas del nanoMIPS con riesgos** | `04 Arq clase4`, fil. 46, 49, 52, 54, 59, 61, 64–66 (+ `05 Arq clase5`, fil. 14, 16, 23, 26 para forwarding) — **sí tiene fuente**, ver trampas | `segmentacion`, `soluciones-segmentacion` |
| ejecución superescalar | `08 Arq clase8`, fil. 44 (+ fil. 9, 10, 12, 18 para la comparación segmentada/supersegmentada/superescalar) | `superescalares` |
| taxonomía de Flynn con SMP/NUMA/cluster | `09 Arq clase9`, fil. 6 (+ fil. 7, 9, 12, 15, 16 para los esquemas funcionales) | `paralelismo` |

Extras que las fichas dejaron señalados y valdría la pena dibujar:

- interconexión mediante un bus / bus tradicional / bus de altas prestaciones —
  `7 anexo clase 07`, fil. 11, 14, 38 → `buses`
- modelo de von Neumann de 3 subsistemas — `03 Arq clase3`, fil. 3 →
  `von-neumann-y-pila`
- evolución de las máquinas de N direcciones — `1 anexo clase 01`, fil. 1–5 →
  `von-neumann-y-pila`
- ventana de registros y su buffer circular — `06 Arq clase6`, fil. 28, 32, 34, 36
  → `risc-cisc`

**No dibujar la estructura de la pila (SP / base / límite):** sólo está descrita en
texto en resúmenes de alumnos, no hay diagrama de cátedra.
