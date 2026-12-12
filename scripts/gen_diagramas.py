#!/usr/bin/env python3
"""Genera los diagramas mnemotécnicos desde data/diagramas.yml.

Reemplaza, dentro de las fichas de docs/temas/, la imagen SVG de PlantUML por
HTML propio: una figura con forma (pirámide, cuadrícula 2x2, lazo, columnas,
diagonal del cauce, bloques) donde cada nodo tiene un rótulo siempre visible y
una descripción que se puede esconder. Eso último es lo que lo convierte en
material de repaso: se cierra todo y queda una autoevaluación.

Es IDEMPOTENTE y edita sólo entre marcas, igual que gen_inline.py:

    <!-- diagrama:inicio NOMBRE -->
    ...HTML generado...
    <!-- diagrama:fin NOMBRE -->

Con `--quitar` hace el camino inverso exacto: saca el bloque y vuelve a poner
la línea de la imagen.

Los .puml NO se borran: siguen alimentando el ejercicio «elegí el diagrama
correcto» de docs/practica/diagramas.md y la galería de docs/diagramas/.

Uso:
    python3 scripts/gen_diagramas.py
    python3 scripts/gen_diagramas.py --quitar
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

import yaml

# La consola de Windows abre en cp1252 y los mensajes llevan comillas angulares
# y tildes: sin esto las rompe (y en algunos casos revienta el script a mitad de
# camino, dejando la edición a medias). Ya pasó en este repo.
for _f in (sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "data" / "diagramas.yml"
TEMAS = RAIZ / "docs" / "temas"
DIAGRAMAS = RAIZ / "docs" / "diagramas"

INICIO = "<!-- diagrama:inicio {} -->"
FIN = "<!-- diagrama:fin {} -->"
BLOQUE = re.compile(
    r"[ \t]*<!-- diagrama:inicio ([^>]+?) -->.*?<!-- diagrama:fin [^>]+? -->",
    re.DOTALL,
)

FORMAS = {"piramide", "cuadricula", "ciclo", "columnas", "cauce", "bloques"}
ROLES = {"neutro", "clave", "ok", "mal", "aviso"}

# Etapas del cauce que el CSS sabe pintar. El guión largo es la parada.
ETAPAS_CAUCE = {"F", "D", "X", "M", "W", "–"}

# --------------------------------------------------------------------------
# Color
#
# Todo el color del diagrama es UN número por nodo: el tono (`--h`), en
# grados de la rueda. El CSS saca de ahí el borde, el fondo, la chapita y el
# riel, con `hsl()`. Un solo número y no tres colores sueltos: así el modo
# claro y el oscuro salen del mismo lugar y nunca se desfasan.
#
# De dónde sale el tono:
#   · si el nodo tiene `rol` con significado (ok / mal / aviso), del rol —el
#     verde y el rojo quieren decir algo y eso no se negocia;
#   · si no, de la POSICIÓN dentro de su parte, recorriendo una rampa.
#
# Esto último es lo que saca al diagrama de «cajas grises con texto adentro»:
# cada nivel de la pirámide, cada paso del ciclo y cada columna tienen su
# color propio, y el color es parte de lo que se recuerda.
# --------------------------------------------------------------------------

TONO_ROL = {
    "ok": 145,      # verde
    "mal": 2,       # rojo
    "aviso": 32,    # naranja
}

# Una rampa por forma. La de la pirámide es un mapa de calor: arriba caliente
# (rápido, caro, chico) y abajo frío (lento, barato, grande).
RAMPAS = {
    "piramide":   [2, 28, 48, 200, 265],
    "ciclo":      [200, 220, 250, 280, 305, 325, 345],
    "columnas":   [2, 32, 145, 205, 275],
    "cuadricula": [205, 145, 2, 275],
    "bloques":    [205, 185, 265, 290, 320, 25, 45, 150, 175],
    "cauce":      [205, 240, 275, 310, 340],
}

# Las 5 etapas del cauce tienen color fijo: son siempre las mismas y conviene
# que el que las ve en el cronograma las reconozca en la referencia.
TONO_ETAPA = {"F": 205, "D": 275, "X": 145, "M": 32, "W": 2}


def tonos(nodos: list, forma: str) -> list:
    """Los tonos de todos los nodos de una parte, calculados de una.

    Un nodo con rol semántico (ok / mal / aviso) toma el tono de su rol, pero
    si hay VARIOS SEGUIDOS con el mismo rol se abren en abanico alrededor de
    ese tono. Hizo falta por el ciclo de instrucción: las 4 fases de la
    gestión de la interrupción son las 4 `aviso` y salían las 4 del mismo
    naranja, que es exactamente lo que un diagrama para memorizar no puede
    hacer. Siguen siendo naranjas —se ve que son una familia y que no son el
    ciclo normal— pero se distinguen una de otra.
    """
    rampa = RAMPAS.get(forma) or RAMPAS["bloques"]
    roles = [n.get("rol") if n.get("rol") in TONO_ROL else None for n in nodos]
    # Si TODA la parte comparte un rol, ese rol no contrasta con nada y el
    # abanico es lo único que separa un nodo de otro: se abre al doble. Es el
    # caso de los 3 tipos de riesgo del cauce, los 3 `mal`.
    uniforme = len(nodos) > 1 and len(set(roles)) == 1 and roles[0] is not None
    paso = 22 if uniforme else 9
    salida: list = []
    i = 0
    while i < len(nodos):
        if roles[i] is None:
            salida.append(rampa[i % len(rampa)])
            i += 1
            continue
        j = i
        while j < len(nodos) and roles[j] == roles[i]:
            j += 1
        corrida = j - i
        for k in range(corrida):
            salida.append(
                (TONO_ROL[roles[i]] + round((k - (corrida - 1) / 2) * paso)) % 360
            )
        i = j
    return salida


def tono(n: dict, i: int, forma: str, heredado: int | None = None) -> int:
    """El tono de un nodo: el del rol si lo tiene, si no el de su posición."""
    rol = n.get("rol")
    if rol in TONO_ROL:
        return TONO_ROL[rol]
    if heredado is not None:
        return heredado
    rampa = RAMPAS.get(forma) or RAMPAS["bloques"]
    return rampa[i % len(rampa)]


# --------------------------------------------------------------------------
# Texto -> HTML
#
# Un subconjunto mínimo de markdown, el que usan las filminas: negrita,
# cursiva, código y viñetas con «•». Se hace acá y no en el navegador para que
# el JS quede chico y para que no haya HTML armado a mano en el cliente.
# --------------------------------------------------------------------------

VINETA = re.compile(r"^(?:•|[①②③④⑤⑥⑦⑧⑨])\s*")
CODIGO = re.compile(r"^`[^`]+`$")


def linea(t: str) -> str:
    """Escapa el HTML y aplica negrita, cursiva y código."""
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    # La negrita usa `.+?` y no `[^*]+` para que pueda contener una cursiva:
    # «**productividad (*throughput*)**» con `[^*]+` no matcheaba y salían los
    # asteriscos crudos en la página.
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", t)
    return t


def rico(t: str | None) -> str:
    """Convierte un bloque de texto a HTML.

    Las reglas, que son las de markdown más una:

    · **Un salto de línea suelto NO corta**: las líneas seguidas se juntan en
      un párrafo. Hace falta porque los textos vienen con las líneas cortadas
      a 79 columnas, y si cada línea fuera un párrafo, una negrita partida al
      medio quedaría con los asteriscos a la vista. Ya pasó.
    · Una línea en blanco abre párrafo nuevo.
    · «•» o «①..⑨» abren un ítem de lista; lo que sigue indentado lo continúa.
      Los círculos numerados se conservan tal cual: son la notación de la
      cátedra.
    · Una línea que es toda código (entre comillas invertidas) va sola, con
      los espacios respetados. Es para los listados de instrucciones, donde
      el alineado es parte de lo que se lee.

    El resultado va en UNA sola línea, sin saltos: una línea en blanco dentro
    de un bloque de HTML hace que el procesador de markdown vuelva a modo
    markdown y meta <p> donde no va.
    """
    if not t:
        return ""

    salida: list[str] = []
    # Cada ítem de la lista se guarda como las LÍNEAS CRUDAS que lo forman y
    # se convierte recién al cerrarlo: si se convirtiera línea por línea, una
    # negrita partida entre dos renglones del mismo ítem volvería a romperse.
    lista: list[list[str]] = []
    parrafo: list[str] = []    # líneas del párrafo en curso
    codigo: list[str] = []     # líneas del listado en curso
    en_vineta = False

    def cerrar_parrafo() -> None:
        if parrafo:
            salida.append(f"<p>{linea(' '.join(parrafo))}</p>")
            parrafo.clear()

    def cerrar_lista() -> None:
        nonlocal en_vineta
        if lista:
            salida.append(
                "<ul>"
                + "".join(f"<li>{linea(' '.join(x))}</li>" for x in lista)
                + "</ul>"
            )
            lista.clear()
        en_vineta = False

    def cerrar_codigo() -> None:
        if codigo:
            cuerpo = "".join(
                f'<span class="dg__codl">{html.escape(x)}</span>' for x in codigo
            )
            salida.append(f'<div class="dg__cod">{cuerpo}</div>')
            codigo.clear()

    def cerrar_todo() -> None:
        cerrar_parrafo()
        cerrar_lista()
        cerrar_codigo()

    for cruda in t.strip("\n").split("\n"):
        s = cruda.strip()

        if not s:
            cerrar_todo()
            continue

        if CODIGO.match(s):
            cerrar_parrafo()
            cerrar_lista()
            codigo.append(s[1:-1])
            continue
        cerrar_codigo()

        if VINETA.match(s):
            cerrar_parrafo()
            # El «•» se saca porque lo pone el <ul>; los círculos numerados se
            # dejan, que es la notación de las filminas.
            lista.append([VINETA.sub("", s) if s.startswith("•") else s])
            en_vineta = True
            continue

        # Continuación: si venimos de una viñeta y la línea viene indentada,
        # es el resto de ese ítem, no un párrafo nuevo.
        if en_vineta and cruda[:1].isspace() and lista:
            lista[-1].append(s)
            continue

        cerrar_lista()
        parrafo.append(s)

    cerrar_todo()
    return "".join(salida)


# --------------------------------------------------------------------------
# Nodos
# --------------------------------------------------------------------------

def eco(texto: str) -> str:
    """La marca de agua gigante de un nodo, si el rótulo es corto.

    Es lo que vuelve reconocible de un vistazo a SISD / SIMD / MISD / MIMD o
    a IRR / IMR / ISR: una sigla enorme y desvaída detrás del texto. Con un
    rótulo largo no entra, así que no se pone.
    """
    limpio = re.sub(r"[*`]", "", texto).strip()
    return f' data-eco="{html.escape(limpio, quote=True)}"' if len(limpio) <= 7 else ""


def nodo_html(n: dict, i: int = 0, total: int = 1, area: str = "",
              forma: str = "bloques", h: int | None = None) -> str:
    """Un nodo: cabecera siempre visible + descripción plegable.

    `i` y `total` los usa la pirámide para calcular el ancho de cada nivel;
    `area` lo usa la cuadrícula para ubicar la celda; `h` es el tono heredado
    (los subnodos toman el de su columna).
    """
    rol = n.get("rol", "neutro")
    rotulo = str(n["r"])
    cab = f'<span class="dg__r">{linea(rotulo)}</span>'
    if n.get("c"):
        cab += f'<span class="dg__c">{linea(str(n["c"]))}</span>'
    partes = [f'<div class="dg__cab">{cab}</div>']
    if n.get("d"):
        partes.append(f'<div class="dg__d">{rico(n["d"])}</div>')
    via = f'<span class="dg__via">{linea(str(n["via"]))}</span>' if n.get("via") else ""
    estilo = f' style="--i:{i};--n:{total};--h:{tono(n, i, forma, h)}'
    estilo += f';grid-area:{area}"' if area else '"'
    return (
        via
        + f'<div class="dg__n" data-rol="{rol}"{eco(rotulo)}{estilo}>'
        + "".join(partes)
        + "</div>"
    )


def columna_html(n: dict, i: int = 0, h: int | None = None) -> str:
    """Una columna de una comparación: cabecera propia y los pasos abajo.

    Los pasos heredan el tono de su columna: así se ve de un golpe qué
    pertenece a qué, que es la gracia de poner las tres técnicas o las tres
    correspondencias una al lado de la otra.
    """
    rol = n.get("rol", "neutro")
    if h is None:
        h = tono(n, i, "columnas")
    cab = f'<span class="dg__col-h">{linea(str(n["r"]))}</span>'
    if n.get("c"):
        cab += f'<span class="dg__col-c">{linea(str(n["c"]))}</span>'
    cuerpo = ""
    if n.get("d"):
        cuerpo += f'<div class="dg__d">{rico(n["d"])}</div>'
    subs = n.get("sub") or []
    if subs:
        cuerpo += (
            '<div class="dg__sub">'
            + "".join(nodo_html(s, k, len(subs), forma="columnas", h=h)
                      for k, s in enumerate(subs))
            + "</div>"
        )
    return (
        f'<div class="dg__col dg__n" data-rol="{rol}"'
        f' style="--h:{h};--i:{i}">'
        # El `data-eco` va en la CABECERA y no en la columna: `attr()` lee el
        # atributo del elemento al que pertenece el pseudo-elemento, no el de
        # su padre, así que puesto arriba la marca de agua salía vacía.
        f'<div class="dg__cab"{eco(str(n["r"]))}>{cab}</div>'
        f"{cuerpo}</div>"
    )


# --------------------------------------------------------------------------
# Formas
# --------------------------------------------------------------------------

def forma_piramide(p: dict) -> str:
    """La pirámide, con su silueta dibujada atrás y los dos ejes al costado.

    Los niveles se ensanchan hacia abajo y el tono va del rojo al violeta:
    arriba caliente —rápido, caro, chico— y abajo frío. El ancho y el color
    dicen lo mismo que el texto, que es de lo que se trata.
    """
    nodos = p["nodos"]
    # En pantalla ancha los dos ejes van a los costados, como las flechas del
    # original de la cátedra; en el celular, arriba y abajo. Lo resuelve el
    # CSS con el mismo marcado.
    ejes = [
        f'<p class="dg__eje dg__eje--{lado}">{linea(str(e))}</p>'
        for lado, e in zip(("a", "b"), p.get("ejes") or [])
    ]
    hs = tonos(nodos, "piramide")
    cuerpo = "".join(
        nodo_html(n, i, len(nodos), forma="piramide", h=hs[i])
        for i, n in enumerate(nodos)
    )
    return (
        f'<div class="dg__piram" style="--n:{len(nodos)}">'
        + (ejes[0] if ejes else "")
        + f'<div class="dg__nodos">{cuerpo}</div>'
        + (ejes[1] if len(ejes) > 1 else "")
        + "</div>"
    )


def forma_cuadricula(p: dict) -> str:
    """Una matriz 2x2 con sus dos ejes.

    La posición de cada celda va en el `style`, no en el CSS. En el CSS haría
    falta `:nth-of-type`, que cuenta hermanos del mismo TIPO de elemento: como
    acá son todos `div`, los selectores de los ejes caían sobre las celdas
    equivocadas y la cuadrícula se armaba sola donde podía. Ya pasó.

        .        ejex0   ejex1
        ejey0    n0      n1
        ejey1    n2      n3
    """
    ejes = "".join(
        f'<div class="dg__ejeX" style="grid-area:1/{i + 2}">{linea(str(e))}</div>'
        for i, e in enumerate(p["ejex"])
    )
    ejes += "".join(
        f'<div class="dg__ejeY" style="grid-area:{i + 2}/1">{linea(str(e))}</div>'
        for i, e in enumerate(p["ejey"])
    )
    hs = tonos(p["nodos"], "cuadricula")
    cuerpo = "".join(
        nodo_html(n, k, 4, area=f"{k // 2 + 2}/{k % 2 + 2}", forma="cuadricula", h=hs[k])
        for k, n in enumerate(p["nodos"])
    )
    return f'<div class="dg__nodos">{ejes}{cuerpo}</div>'


def forma_ciclo(p: dict) -> str:
    """Los pasos numerados sobre un riel que vuelve al principio.

    El riel va pintado con un degradado entre el tono del primer paso y el
    del último: el lazo tiene dirección y se ve cuál es.
    """
    nodos = p["nodos"]
    hs = tonos(nodos, "ciclo")
    cuerpo = "".join(
        nodo_html(n, i, len(nodos), forma="ciclo", h=hs[i])
        for i, n in enumerate(nodos)
    )
    h0, h1 = hs[0], hs[-1]
    vuelta = ""
    if p.get("vuelta"):
        vuelta = f'<p class="dg__vuelta">{linea(str(p["vuelta"]))}</p>'
    return (
        f'<div class="dg__nodos" style="--h0:{h0};--h1:{h1}">{cuerpo}</div>'
        f"{vuelta}"
    )


def forma_columnas(p: dict) -> str:
    nodos = p["nodos"]
    hs = tonos(nodos, "columnas")
    cuerpo = "".join(columna_html(n, i, hs[i]) for i, n in enumerate(nodos))
    return f'<div class="dg__nodos" style="--cols:{len(nodos)}">{cuerpo}</div>'


def forma_cauce(p: dict) -> str:
    ciclos = int(p["ciclos"])
    cab = "".join(f"<th>{c}</th>" for c in range(1, ciclos + 1))
    filas = []
    for f in p["filas"]:
        desde = int(f.get("desde", 1))
        etapas = list(f["etapas"])
        celdas = []
        for c in range(1, ciclos + 1):
            k = c - desde
            if 0 <= k < len(etapas):
                e = etapas[k]
                h = TONO_ETAPA.get(e)
                est = f' style="--h:{h}"' if h is not None else ""
                celdas.append(
                    f'<td class="et" data-e="{html.escape(e)}"{est}>{html.escape(e)}</td>'
                )
            else:
                celdas.append("<td></td>")
        filas.append(
            f'<tr><th>{linea(str(f["i"]))}</th>' + "".join(celdas) + "</tr>"
        )
    tabla = (
        '<div class="dg__grilla"><table><thead><tr><th></th>'
        + cab
        + "</tr></thead><tbody>"
        + "".join(filas)
        + "</tbody></table></div>"
    )
    # La referencia lleva el color de cada etapa. Antes el CSS leía un `--c`
    # que nadie definía, así que los cuadraditos salían todos grises y la
    # referencia no servía para nada.
    ref = ""
    if p.get("ref"):
        trozos = []
        for x in p["ref"]:
            etapa = str(x).split()[0] if str(x).split() else ""
            h = TONO_ETAPA.get(etapa)
            estilo = f' style="--h:{h}"' if h is not None else ""
            trozos.append(f"<span{estilo}>{linea(str(x))}</span>")
        ref = '<p class="dg__ref">' + "".join(trozos) + "</p>"
    nx = p.get("nodos") or []
    extra = "".join(
        nodo_html(n, i, len(nx), forma="cauce") for i, n in enumerate(nx)
    )
    if extra:
        extra = f'<div class="dg__nodos">{extra}</div>'
    return tabla + ref + extra


def forma_bloques(p: dict) -> str:
    """Bloques encadenados, con flecha entre uno y el siguiente.

    Donde el nodo trae `via`, la flecha es ésa y lleva su etiqueta; donde no,
    se dibuja una flecha pelada. Sin eso la columna de bloques se leía como
    una lista y no como un recorrido, que es lo que es.
    """
    nodos = p["nodos"]
    hs = tonos(nodos, "bloques")
    trozos = []
    for i, n in enumerate(nodos):
        if i and not n.get("via") and not n.get("grupo"):
            trozos.append('<span class="dg__flecha" aria-hidden="true"></span>')
        h = hs[i]
        if n.get("grupo"):
            if i:
                trozos.append('<span class="dg__flecha" aria-hidden="true"></span>')
            subs = n.get("sub") or []
            dentro = "".join(
                nodo_html(s, k, len(subs), forma="bloques") for k, s in enumerate(subs)
            )
            trozos.append(
                f'<div class="dg__grupo" style="--h:{h}">'
                f'<p class="dg__grupo-h">{linea(str(n["grupo"]))}</p>{dentro}</div>'
            )
        else:
            trozos.append(nodo_html(n, i, len(nodos), forma="bloques", h=h))
    return f'<div class="dg__nodos">{"".join(trozos)}</div>'


RENDER = {
    "piramide": forma_piramide,
    "cuadricula": forma_cuadricula,
    "ciclo": forma_ciclo,
    "columnas": forma_columnas,
    "cauce": forma_cauce,
    "bloques": forma_bloques,
}


OFICIALES = Path(__file__).resolve().parent.parent / "docs" / "diagramas" / "oficiales"


def oficial_html(d: dict) -> str:
    """El mismo tema, con la FORMA que le dio la cátedra.

    El diagrama mnemotécnico de arriba está pensado para acordarse; éste
    está para reconocer. Es el que el profesor dibujó en clase y el que
    va a esperar ver en la hoja, así que los dos hacen falta y ninguno
    reemplaza al otro.

    **No es la imagen de la filmina.** Es un redibujo: la misma
    estructura y los mismos rótulos, hechos de nuevo en SVG. Las fuentes
    son material de cátedra y el repo es público —`fuentes/` está en
    `.gitignore` justamente por eso—, así que acá no se publica ni un
    byte del PDF. La regla número uno rige igual: lo que dice el dibujo
    sale de la filmina citada y nada más.

    Arranca plegado. El orden pedagógico es intentar el mnemotécnico
    primero y recién después mirar el oficial.
    """
    o = d.get("oficial")
    if not o:
        return ""
    svg = (OFICIALES / o["archivo"]).read_text(encoding="utf-8")
    # El comentario de cabecera dice de qué filmina sale; no va al HTML.
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    # Una línea en blanco acá devuelve el markdown a modo markdown y mete
    # un <p> en el medio. Es la misma trampa que en diagrama_html().
    svg = " ".join(l.strip() for l in svg.splitlines() if l.strip())
    # div, no p: rico() emite párrafos y un <p> dentro de otro es HTML
    # inválido —el navegador lo parte y se pierde el estilo—.
    nota = f'<div class="of__nota">{rico(o["nota"])}</div>' if o.get("nota") else ""
    return (
        '<details class="of__caja">'
        f'<summary><strong>Como lo dio la cátedra</strong> '
        f'<span>{linea(o["resumen"])}</span></summary>'
        f'<div class="of__marco">{svg}</div>'
        f"{nota}"
        f'<p class="fuentes">Redibujado de: {o["cita"]}. '
        "No es la imagen de la filmina.</p>"
        "</details>"
    )


def diagrama_html(nombre: str, d: dict, con_fuente: bool = True) -> str:
    """La figura completa, en UNA línea (ver el comentario de rico()).

    El título NO se dibuja: tanto en la ficha como en la galería el diagrama
    va debajo de un encabezado que dice exactamente lo mismo, y verlo dos
    veces seguidas distrae. Va como `aria-label` de la figura, que es lo que
    necesita un lector de pantalla para anunciarla.
    """
    cab = ""
    if d.get("mnemo"):
        cab += f'<p class="dg__mnemo">{linea(str(d["mnemo"]))}</p>'

    partes = []
    for p in d["partes"]:
        f = p["forma"]
        pt = f'<p class="dg__pt">{linea(str(p["titulo"]))}</p>' if p.get("titulo") else ""
        partes.append(
            f'<div class="dg__parte dg-{f}">{pt}{RENDER[f](p)}</div>'
        )

    notas = "".join(f'<div class="dg__nota">{rico(n)}</div>' for n in (d.get("notas") or []))
    # En la galería la página ya trae su propio pie de fuente debajo de cada
    # diagrama: repetirlo adentro de la figura lo mostraría dos veces.
    fuente = f'<p class="fuentes">Fuente: {d["fuente"]}</p>' if con_fuente else ""

    etiqueta = html.escape(str(d["titulo"]), quote=True)
    # `inicio: cerrado` arranca con las descripciones escondidas la primera
    # vez. Lo necesita la cuadrícula de Flynn: con las 4 celdas abiertas la
    # matriz 2x2 mide una pantalla y media y deja de leerse como matriz, que
    # es justamente lo que hay que recordar. Una vez que el alumno toca algo,
    # manda lo que quedó en localStorage.
    ini = f' data-inicio="{d["inicio"]}"' if d.get("inicio") else ""
    return (
        f'<figure class="dg" data-esquema="{html.escape(nombre)}"{ini}'
        f' aria-label="Diagrama: {etiqueta}">'
        f'<div class="dg__titulo">{cab}</div>'
        + "".join(partes)
        + notas
        + fuente
        + (oficial_html(d) if con_fuente else "")
        + "</figure>"
    )


# --------------------------------------------------------------------------
# Validación
#
# Un diagrama mal armado no rompe el build: publica un esquema equivocado, que
# es peor. Por eso se aborta con exit 1, igual que gen_practica.py.
# --------------------------------------------------------------------------

def validar(ds: dict) -> list[str]:
    fallos = []
    # Un `oficial` que apunta a un SVG que no está publica el diagrama sin
    # la versión de la cátedra y sin avisar. Se aborta, como todo acá.
    for nombre, d in ds.items():
        o = (d or {}).get("oficial")
        if not o:
            continue
        for campo in ("archivo", "resumen", "cita"):
            if not o.get(campo):
                fallos.append(f"{nombre}: oficial sin `{campo}`")
        if o.get("archivo") and not (OFICIALES / o["archivo"]).exists():
            fallos.append(f"{nombre}: no existe docs/diagramas/oficiales/{o['archivo']}")
    for nombre, d in ds.items():
        pre = f"{nombre}:"
        for campo in ("titulo", "fuente", "partes", "fichas", "reemplaza", "alt"):
            if not d.get(campo):
                fallos.append(f"{pre} falta «{campo}»")
        if not d.get("partes"):
            continue

        # `reemplaza` ya NO tiene que corresponder a un .puml. Desde el
        # 11/12/2026 los PlantUML no se renderizan ni se muestran en ninguna
        # parte del sitio, así que un diagrama nuevo no tiene —ni necesita—
        # un .puml del que venga; el campo quedó como el slug con el que se
        # identifica el diagrama y la imagen que `--quitar` deja en su lugar.
        # Es la misma relajación que ya se le hizo a gen_practica.py.
        # Lo que sí tiene que ser único: dos diagramas con el mismo slug se
        # pisarían el bloque en la ficha.
        gemelos = [n for n, o in ds.items() if o and o.get("reemplaza") == d["reemplaza"]]
        if len(gemelos) > 1:
            fallos.append(
                f"{pre} «reemplaza: {d['reemplaza']}» lo usan también: "
                + ", ".join(n for n in gemelos if n != nombre)
            )

        for ficha in d.get("fichas") or []:
            if not (TEMAS / f"{ficha}.md").exists():
                fallos.append(f"{pre} la ficha «{ficha}» no existe en docs/temas/")

        for k, p in enumerate(d["partes"], 1):
            pp = f"{pre} parte {k}:"
            f = p.get("forma")
            if f not in FORMAS:
                fallos.append(f"{pp} forma «{f}» desconocida (hay: {sorted(FORMAS)})")
                continue

            nodos = p.get("nodos") or []
            if f != "cauce" and not nodos:
                fallos.append(f"{pp} sin nodos")

            for n in nodos:
                if not isinstance(n, dict):
                    fallos.append(f"{pp} un nodo no es un mapa: {n!r}")
                    continue
                if not n.get("r") and not n.get("grupo"):
                    fallos.append(f"{pp} un nodo sin «r» (rótulo) ni «grupo»")
                if n.get("rol") and n["rol"] not in ROLES:
                    fallos.append(f"{pp} rol «{n['rol']}» desconocido (hay: {sorted(ROLES)})")
                for s in n.get("sub") or []:
                    if not s.get("r"):
                        fallos.append(f"{pp} un subnodo sin «r» (rótulo)")
                    if s.get("rol") and s["rol"] not in ROLES:
                        fallos.append(f"{pp} rol «{s['rol']}» desconocido en un subnodo")

            if f == "piramide" and len(nodos) < 2:
                fallos.append(f"{pp} una pirámide necesita al menos 2 niveles")

            if f == "cuadricula":
                if len(nodos) != 4:
                    fallos.append(f"{pp} la cuadrícula es 2x2: tiene que haber 4 nodos")
                if len(p.get("ejex") or []) != 2 or len(p.get("ejey") or []) != 2:
                    fallos.append(f"{pp} la cuadrícula necesita «ejex» y «ejey» con 2 cada uno")

            if f == "columnas" and not any(n.get("sub") or n.get("d") for n in nodos):
                fallos.append(f"{pp} columnas sin ningún contenido («sub» o «d»)")

            if f == "cauce":
                if not p.get("ciclos") or not p.get("filas"):
                    fallos.append(f"{pp} el cauce necesita «ciclos» y «filas»")
                    continue
                for fila in p["filas"]:
                    if not fila.get("i") or not fila.get("etapas"):
                        fallos.append(f"{pp} una fila sin «i» o sin «etapas»")
                        continue
                    malas = set(fila["etapas"]) - ETAPAS_CAUCE
                    if malas:
                        fallos.append(
                            f"{pp} etapas sin color en el CSS: {sorted(malas)} "
                            f"(hay: {sorted(ETAPAS_CAUCE)})"
                        )
                    fin = int(fila.get("desde", 1)) + len(fila["etapas"]) - 1
                    if fin > int(p["ciclos"]):
                        fallos.append(
                            f"{pp} la fila «{fila['i']}» termina en el ciclo {fin}, "
                            f"pero el cronograma tiene {p['ciclos']}"
                        )
    return fallos


# --------------------------------------------------------------------------
# Inyección en las fichas
# --------------------------------------------------------------------------

def imagen(d: dict, prefijo: str = "../diagramas/") -> str:
    return f"![{d['alt']}]({prefijo}{d['reemplaza']}.svg)"


def una(ruta: Path, trabajos: list[tuple[str, dict]], quitar: bool,
        prefijo: str, con_fuente: bool) -> bool:
    """Inyecta (o quita) en un archivo. Devuelve si lo tocó."""
    texto = original = ruta.read_text(encoding="utf-8")

    for nombre, d in trabajos:
        marcaI = INICIO.format(nombre)
        marcaF = FIN.format(nombre)
        nuevo = (
            imagen(d, prefijo)
            if quitar
            else f"{marcaI}\n{diagrama_html(nombre, d, con_fuente)}\n{marcaF}"
        )

        # Primero intentamos pisar un bloque ya inyectado (idempotencia); si
        # no hay, buscamos la línea de la imagen.
        #
        # OJO: no sirve preguntar «¿cambió el texto?» para saber si el bloque
        # estaba. En una segunda corrida sin cambios el reemplazo es idéntico
        # al original, el texto no cambia, y daría el aviso de «no lo
        # encontré» aunque esté ahí. Por eso la marca se lleva aparte.
        visto = []

        def cambiar(m: re.Match, _n: str = nombre, _v: str = nuevo) -> str:
            if m.group(1).strip() != _n:
                return m.group(0)
            visto.append(True)
            return _v

        texto = BLOQUE.sub(cambiar, texto)

        if not visto:
            img = imagen(d, prefijo)
            if img in texto:
                texto = texto.replace(img, nuevo)
            elif not quitar:
                print(
                    f"AVISO  {ruta.name}: no se encontró ni el bloque de "
                    f"«{nombre}» ni su línea de imagen — se saltea",
                    file=sys.stderr,
                )

    if texto != original:
        ruta.write_text(texto, encoding="utf-8")
        return True
    return False


def inyectar(ds: dict, quitar: bool) -> int:
    # Qué diagramas van en cada ficha.
    porFicha: dict[str, list[str]] = {}
    for nombre, d in ds.items():
        for ficha in d["fichas"]:
            porFicha.setdefault(ficha, []).append(nombre)

    tocadas = 0
    for ficha, nombres in sorted(porFicha.items()):
        if una(TEMAS / f"{ficha}.md", [(n, ds[n]) for n in nombres],
               quitar, "../diagramas/", con_fuente=True):
            tocadas += 1

    # La galería los lleva a todos. Ahí las imágenes se referencian por el
    # nombre pelado, porque el .md está en la misma carpeta, y la página ya
    # trae su propio pie de fuente debajo de cada una.
    galeria = DIAGRAMAS / "index.md"
    if galeria.exists():
        if una(galeria, sorted(ds.items()), quitar, "", con_fuente=False):
            tocadas += 1

    return tocadas


def main() -> int:
    quitar = "--quitar" in sys.argv

    if not DATOS.exists():
        print(f"ERROR  falta {DATOS.relative_to(RAIZ)}", file=sys.stderr)
        return 1

    ds = yaml.safe_load(DATOS.read_text(encoding="utf-8"))["diagramas"]

    fallos = validar(ds)
    if fallos:
        print(f"ERROR  {len(fallos)} problema(s) en data/diagramas.yml:", file=sys.stderr)
        for f in fallos:
            print(f"  · {f}", file=sys.stderr)
        return 1

    n = inyectar(ds, quitar)
    verbo = "quitados de" if quitar else "inyectados en"
    print(f"OK  {len(ds)} diagramas {verbo} {n} ficha(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
