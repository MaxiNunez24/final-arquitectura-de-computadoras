#!/usr/bin/env python3
"""Audiolibro del sitio: lee las fichas con Piper y deja un MP3 por tema.

Para escuchar el material yendo a la facultad. La voz es **Piper**
(`es_AR-daniela-high`), que corre en la máquina, sin internet y sin mandar el
texto a ningún lado — la misma que usa `motor-animaciones` para narrar los
videos.

REGLA NÚMERO UNO: **el audio es la ficha leída, no un resumen.** No se
reescribe ni se condensa nada; lo único que se toca son unas pocas
sustituciones de pronunciación (ver PRONUNCIACION), porque «E/S» leído letra
por letra no se entiende. Lo que no se puede leer en voz alta —tablas,
widgets, diagramas, pies de fuente— se saltea, no se resume.

Deja, por cada tema, en `web/public/audio/`:

    <slug>.mp3        el audio
    <slug>.json       los capítulos (título y segundo de arranque)
    <slug>.sha        el hash del texto leído, para no regenerar al pedo

y mete el reproductor en la ficha, entre marcas, como gen_diagramas.py.

Uso:
    python3 scripts/gen_audio.py              # los que cambiaron
    python3 scripts/gen_audio.py --tema dma   # uno solo
    python3 scripts/gen_audio.py --forzar     # todos de nuevo
    python3 scripts/gen_audio.py --solo-texto # qué se leería, sin sintetizar
    python3 scripts/gen_audio.py --quitar     # saca los reproductores

Hace falta:
    pip install piper-tts
    la voz es_AR-daniela-high en %LOCALAPPDATA%/motor-animaciones/voces/
    ffmpeg (usa el de motor-animaciones si está, o el del PATH)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

for _f in (sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

RAIZ = Path(__file__).resolve().parent.parent
TEMAS = RAIZ / "docs" / "temas"
SALIDA = RAIZ / "web" / "public" / "audio"

def base_del_config() -> str:
    """El `base` sale de astro.config.mjs, igual que en a_astro.py.

    Hardcodear «/final-arquitectura-de-computadoras» acá sería una segunda
    fuente de verdad: el día que cambie el nombre del repo, los MP3 darían
    404 y el resto del sitio no.
    """
    cfg = (RAIZ / "web" / "astro.config.mjs").read_text(encoding="utf-8")
    m = re.search(r"^const base = '([^']*)'", cfg, re.M)
    if not m:
        raise SystemExit("ERROR: no encontré `const base` en web/astro.config.mjs")
    return m.group(1).rstrip("/")


INICIO = "<!-- audio:inicio {} -->"
FIN = "<!-- audio:fin {} -->"
BLOQUE = re.compile(
    r"[ \t]*<!-- audio:inicio ([^>]+?) -->.*?<!-- audio:fin [^>]+? -->\n?",
    re.DOTALL,
)

VOZ = Path(
    os.environ.get("VOZ_PIPER")
    or Path(os.environ.get("LOCALAPPDATA", Path.home()))
    / "motor-animaciones" / "voces" / "es_AR-daniela-high.onnx"
)

# 32 kbps mono alcanza de sobra para una voz sintética y mantiene el repo en
# un tamaño razonable: el sitio entero son varias horas de audio.
BITRATE = "32k"

# Silencio entre segmentos, en segundos. El punto final de cada oración ya lo
# pone Piper; esto separa los párrafos y marca los títulos.
PAUSA = {1: 1.0, 2: 0.9, 3: 0.6, 0: 0.35}

# --------------------------------------------------------------------------
# Pronunciación
#
# SÓLO para que se entienda al escuchar. No cambia lo que dice la ficha: son
# las mismas palabras, escritas como se pronuncian. Cualquier agregado acá
# tiene que ser de este tipo; si hace falta explicar algo, va en la ficha.
# --------------------------------------------------------------------------
# EL ORDEN IMPORTA: la lista se aplica de arriba abajo, así que lo más
# largo va primero (DMAC antes que DMA, GHz antes que Hz). Y las siglas van
# antes que los símbolos, porque una barra convertida rompe «MB/s».
PRONUNCIACION = [
    # --- Siglas que en clase se DELETREAN -------------------------------
    # Piper las lee como si fueran palabras: «CPU» sale «cupú» y «PSW»
    # directamente no sale. Escritas letra por letra en castellano, suenan
    # como las dice el profesor. Las que SÍ se dicen como palabra —PIC,
    # RISC, CISC, NUMA, UMA, MESI, SIMD, MIMD, SISD, MISD, MIPS, FIFO— no
    # están acá a propósito: ésas Piper ya las dice bien.
    (r"\bDMAC\b", "de eme a ce"),
    (r"\bDMA\b", "de eme a"),
    (r"\bCPU\b", "ce pe u"),
    (r"\bPSW\b", "pe ese doble ve"),
    (r"\bALU\b", "a ele u"),
    (r"\bIRR\b", "i erre erre"),
    (r"\bIMR\b", "i eme erre"),
    (r"\bISR\b", "i ese erre"),
    (r"\bEOI\b", "e o i"),
    (r"\bSMP\b", "ese eme pe"),
    (r"\bIPL\b", "i pe ele"),
    (r"\bMPL\b", "eme pe ele"),
    (r"\bHLL\b", "hache ele ele"),
    (r"\bTLB\b", "te ele be"),
    (r"\bLRU\b", "ele erre u"),
    (r"\bLFU\b", "ele efe u"),
    (r"\bPCI\b", "pe ce i"),
    (r"\bPIO\b", "pe i o"),
    (r"\bSCSI\b", "ese ce ese i"),
    (r"\bIDE\b", "i de e"),
    # Las tres dependencias. Dichas como palabra, «WAW» sale «guau» y no se
    # distingue de «WAR». Deletreadas no hay confusión posible, y en la
    # ficha la expansión viene justo al lado.
    (r"\bRAW\b", "erre a doble ve"),
    (r"\bWAR\b", "doble ve a erre"),
    (r"\bWAW\b", "doble ve a doble ve"),
    # Registros y unidades con nombre de dos letras.
    (r"\bPSW\b", "pe ese doble ve"),
    (r"\bSP\b", "ese pe"),
    (r"\bPC\b", "pe ce"),
    (r"\bIR\b", "i erre"),
    (r"\bMAR\b", "eme a erre"),
    (r"\bMBR\b", "eme be erre"),
    (r"\bUC\b", "u ce"),
    (r"\bUM\b", "u eme"),
    (r"\bEP\b", "e pe"),
    (r"\bMP\b", "eme pe"),
    (r"\bMC\b", "eme ce"),
    (r"\bMI\b", "eme i"),
    (r"\bMD\b", "eme de"),
    (r"\bSO\b", "ese o"),
    (r"\bCOD\b", "ce o de"),
    (r"\bBR\b", "be erre"),
    (r"\bIntR\b", "int erre"),
    (r"\bIntA\b", "int a"),
    (r"\bRTI\b", "erre te i"),
    (r"\bCLI\b", "ce ele i"),
    (r"\bSTI\b", "ese te i"),
    # Simuladores y procesadores que aparecen todo el tiempo.
    (r"\bnanoMIPS\b", "nano mips"),
    (r"\bWinMIPS64\b", "win mips sesenta y cuatro"),
    (r"\bMIPS64\b", "mips sesenta y cuatro"),
    (r"\bMSX88\b", "eme ese equis ochenta y ocho"),
    (r"\bVonSim\b", "von sim"),
    (r"\bi80x86\b", "i ochenta equis ochenta y seis"),
    (r"\bM68xxx\b", "eme sesenta y ocho mil"),
    # Instrucciones de dos letras: «LW» y «SW» leídas como palabra no se
    # entienden, y son las dos del ejemplo del adelantamiento.
    (r"\bLW\b", "ele doble ve"),
    (r"\bSW\b", "ese doble ve"),
    (r"\bBEQ\b", "be e cu"),
    (r"\bJAL\b", "jal"),
    (r"\bJR\b", "jota erre"),
    # Los registros del cauce del nanoMIPS, que la clase 4 nombra todo el
    # tiempo al explicar las 5 fases.
    (r"\bRS\b", "erre ese"),
    (r"\bRT\b", "erre te"),
    (r"\bRD\b", "erre de"),
    # La penalización por fallo y la tasa de fallos de la fórmula del
    # tiempo de acceso medio. Las variables se DELETREAN, no se traducen:
    # decir «tiempo de acceso a la caché» donde la ficha escribe
    # «taccesoMC» ya sería reescribir el contenido.
    (r"\bPF\b", "pe efe"),
    (r"\bTF\b", "te efe"),
    (r"\btacceso([A-Z]{2})\b", lambda m: "t acceso " + " ".join(
        {"M": "eme", "C": "ce", "P": "pe"}.get(c, c.lower()) for c in m.group(1))),
    (r"\btCPU\b", "t ce pe u"),
    # Registros y líneas numeradas. Sin esto, «IR0» y «I1» salen como una
    # palabra sola que no se entiende.
    (r"\bIR(\d)\b", r"i erre \1"),
    (r"\bINT(\d)\b", r"int \1"),
    (r"\bR(\d{1,2})\b", r"erre \1"),
    (r"\bI(\d{1,2})\b", r"i \1"),
    (r"\bF(\d{1,2})\b", r"efe \1"),
    (r"\bL([123])\b", r"ele \1"),
    # Hexadecimal de la práctica del PIC: «22H» es «veintidós hache». La
    # h va en minúscula tanto como en mayúscula: la ficha usa las dos
    # («FEh» y «24H») porque así están en las filminas.
    (r"\b([0-9A-F]{1,4})[hH]\b", r"\1 hache"),

    # --- Unidades -------------------------------------------------------
    # Van antes que la barra, que las rompería.
    (r"\bMB/s\b", "megabytes por segundo"),
    (r"\bGB/s\b", "gigabytes por segundo"),
    (r"\bKB/s\b", "kilobytes por segundo"),
    (r"\bGHz\b", "gigahertz"),
    (r"\bMHz\b", "megahertz"),
    (r"\bKB\b", "kilobytes"),
    (r"\bMB\b", "megabytes"),
    (r"\bGB\b", "gigabytes"),
    (r"\bTB\b", "terabytes"),
    (r"\bns\b", "nanosegundos"),
    (r"\bms\b", "milisegundos"),
    (r"\bµs\b", "microsegundos"),
    # «10.000.000's de ns» es «del orden de»: el apóstrofo no se lee.
    (r"(\d)'s\b", r"\1"),

    # --- Lo que ya estaba ------------------------------------------------
    (r"\bE/S\b", "entrada salida"),
    (r"\bentrada/salida\b", "entrada salida"),
    (r"\bn\.º\b", "número"),
    (r"\bN\.º\b", "Número"),
    (r"\bnº\b", "número"),
    (r"×", " por "),
    (r"\s*=\s*", " igual a "),
    (r"−", " menos "),
    # Los símbolos matemáticos que quedan sueltos en el texto corrido.
    # Se LEEN, no se interpretan: «> 98 %» es «más de 98 por ciento»,
    # que es exactamente lo que dice el símbolo.
    (r">\s*(?=\d)", "más de "),
    (r"<\s*(?=\d)", "menos de "),
    (r"≥\s*(?=\d)", "al menos "),
    (r"≤\s*(?=\d)", "como mucho "),
    (r"\blog₂\s*", "logaritmo en base 2 de "),
    (r"\^([A-Za-z0-9]+)\^", r" elevado a \1"),
    (r"→", ", "),
    (r"↑", " "),
    (r"↓", " "),
    (r"↺", " "),
    (r"[•·–—]", ", "),
    (r"✔", "Sí: "),
    (r"✘", "No: "),
    (r"\[sic\]", ""),
    (r"\bfil\.", "filmina"),
    (r"\bpp?\.", "página"),
    (r"\bEj\.:", "Por ejemplo:"),
    (r"\bej\.:", "por ejemplo:"),
    # Un guion entre palabras es una pausa rara: «write-through» sale
    # cortado en dos. Sin guion la voz lo dice de corrido.
    (r"(?<=[a-zA-Z])-(?=[a-zA-Z])", " "),
    # Una barra entre palabras se lee «barra». Se dice «o».
    (r"(?<=[a-záéíóúñ])/(?=[a-záéíóúñ])", " o "),
]

# Lo único que el audio dice y la ficha no: una señal de navegación hacia lo
# que no se puede leer en voz alta.
#
# Antes decía «Acá va una tabla: está en la ficha» y listo. El problema es
# que una ficha tiene hasta diez tablas y todas sonaban igual: escuchando no
# había forma de saber a CUÁL mandaba. Ahora van numeradas por tema —«Ver la
# tabla 3»— y el anexo que queda abajo del reproductor dice qué es cada una
# y en qué sección está. Eso es lo que lo vuelve usable escuchando.
AVISO_TABLA = "Ver la tabla {n} en el anexo."
AVISO_CODIGO = "Ver el listado {n} en el anexo."
AVISO_FORMULA = "Ver la fórmula {n} en el anexo."

# Palabras de enlace del castellano. Si una línea con «=» trae una de
# éstas, es una oración y se dice; si no trae ninguna, es una fórmula y
# va al anexo. Equivocarse para el lado de la fórmula SILENCIA
# contenido, así que el chequeo está puesto para errar hacia la oración.
VINCULOS = (r"\b(que|de|del|la|el|los|las|en|con|es|son|por|para|y|o|un|una|"
            r"se|al|si|decir|cada|su|sus|como|más|menos|donde|cuando)\b")

# Bloques generados que no se leen: el widget no tiene sentido en audio y el
# diagrama se narra aparte, desde data/diagramas.yml.
GENERADOS = re.compile(
    r"<!-- (?:practica|diagrama):inicio [^>]+? -->.*?"
    r"<!-- (?:practica|diagrama):fin [^>]+? -->",
    re.DOTALL,
)


# --------------------------------------------------------------------------
# Los diagramas
#
# En la ficha son HTML generado, que no se puede leer en voz alta. Pero el
# contenido existe estructurado en data/diagramas.yml, así que el audio lo
# narra desde ahí: rótulo, clave y descripción de cada nodo, en el orden en
# que están dibujados. Es el mismo texto que se ve en la página.
# --------------------------------------------------------------------------

_DIAGRAMAS: dict | None = None


def diagramas() -> dict:
    global _DIAGRAMAS
    if _DIAGRAMAS is None:
        import yaml
        ruta = RAIZ / "data" / "diagramas.yml"
        _DIAGRAMAS = (
            yaml.safe_load(ruta.read_text(encoding="utf-8"))["diagramas"]
            if ruta.exists() else {}
        )
    return _DIAGRAMAS


def _nodo_dicho(n: dict, salida: list[str]) -> None:
    cabeza = str(n.get("r") or n.get("grupo") or "").strip()
    if n.get("c"):
        cabeza = f"{cabeza}: {n['c']}"
    if cabeza:
        salida.append(cabeza.rstrip(".") + ".")
    if n.get("d"):
        salida.append(str(n["d"]).strip())
    for s in n.get("sub") or []:
        _nodo_dicho(s, salida)


def narracion_diagrama(nombre: str) -> str:
    """Markdown plano con el contenido del diagrama, para que lo lea Piper."""
    d = diagramas().get(nombre)
    if not d:
        return ""
    dicho: list[str] = [f"### {d['titulo']}"]
    if d.get("mnemo"):
        dicho.append(str(d["mnemo"]))
    for p in d.get("partes") or []:
        if p.get("titulo"):
            dicho.append(str(p["titulo"]).rstrip(".") + ".")
        for e in p.get("ejes") or []:
            dicho.append(str(e))
        for e in (p.get("ejex") or []) + (p.get("ejey") or []):
            dicho.append(str(e).rstrip(".") + ".")
        for n in p.get("nodos") or []:
            _nodo_dicho(n, dicho)
        if p.get("vuelta"):
            dicho.append(str(p["vuelta"]).rstrip(".") + ".")
    for n in d.get("notas") or []:
        dicho.append(str(n).strip())
    return "\n\n".join(dicho)


# --------------------------------------------------------------------------
# De markdown a algo que se pueda leer en voz alta
# --------------------------------------------------------------------------

def sin_marcado(t: str) -> str:
    """Saca el marcado y NADA MÁS: el texto como está escrito.

    Es lo que va al anexo, que se LEE con los ojos. Pasarle las
    sustituciones de pronunciación dejaría «IPL» escrito «i pe ele», que es
    correcto para la voz y absurdo en la página.
    """
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"\*(.+?)\*", r"\1", t)
    t = re.sub(r"`([^`]*)`", r"\1", t)
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"\s+", " ", t).strip()


def limpiar_linea(t: str) -> str:
    """Saca el marcado de una línea y la deja COMO SE DICE."""
    t = sin_marcado(t)
    for patron, con in PRONUNCIACION:
        t = re.sub(patron, con, t)
    t = re.sub(r"\s+", " ", t).strip()

    # Las sustituciones de arriba dejan puntuación doble: un inciso entre
    # rayas «—suspender—» se vuelve «, suspender,» y pegado a un punto queda
    # «, .». Si eso llega a Piper, lo lee como dos pausas seguidas.
    t = re.sub(r"(?:\s*,)+(\s*[,.;:])", r"\1", t)
    t = re.sub(r"\s+([,.;:?!])", r"\1", t)
    t = re.sub(r",\s*\.", ".", t)
    t = re.sub(r"^[\s,;:]+", "", t)
    t = re.sub(r"[\s,]+$", "", t)
    return t


def segmentos(md: str) -> tuple[list[tuple[int, str]], list[dict]]:
    """Devuelve (lo que se lee, el anexo).

    Lo que se lee es una lista de (nivel, texto): nivel 1/2/3 son los
    títulos —sirven para los capítulos y para la pausa— y 0 es texto
    corrido.

    El anexo es la lista de lo que NO se pudo leer: cada tabla y cada
    listado de código, numerados por tema, con sus encabezados y la sección
    donde están. El audio los nombra por su número («Ver la tabla 3 en el
    anexo») y el anexo impreso los identifica.

    Se saltea además: los bloques generados, el HTML y los pies de fuente.
    Una tabla leída de corrido no se entiende, y las rutas de los PDF menos.
    """
    md = re.sub(
        r"<!-- diagrama:inicio ([^>]+?) -->.*?<!-- diagrama:fin [^>]+? -->",
        lambda m: narracion_diagrama(m.group(1).strip()),
        md,
        flags=re.DOTALL,
    )
    md = GENERADOS.sub("", md)
    md = re.sub(r"<script.*?</script>", "", md, flags=re.DOTALL)
    md = re.sub(r"<p class=\"fuentes\">.*?</p>", "", md, flags=re.DOTALL)
    md = re.sub(r"<!--.*?-->", "", md, flags=re.DOTALL)

    def es_formula(x: str) -> bool:
        """¿Esta línea es una fórmula y no una oración?

        Leída de corrido no se entiende: «ttotal = tcpu + tmem_inst»
        sale como tres palabras inventadas seguidas. Va al anexo igual
        que una tabla.

        El criterio es a propósito estrecho, porque equivocarse para el
        otro lado SILENCIA contenido: tiene que tener un «=», algún
        operador o número, ser corta y no terminar en dos puntos —«y por
        lo tanto:» es una oración que presenta la fórmula, no la
        fórmula—.
        """
        if "=" not in x or x.rstrip().endswith(":"):
            return False
        if len(x.split()) > 14:
            return False
        if not re.search(r"[0-9+\-×·/]", x):
            return False
        # Y, sobre todo: una fórmula no tiene palabras de enlace. Este
        # chequeo es el que salva las oraciones que de paso llevan un
        # «=», como «Es decir: 1 instrucción = 1 ciclo de reloj», que
        # mandadas al anexo se perderían del audio.
        return not re.search(VINCULOS, x.lower())

    def a_formula(x: str) -> None:
        n = sum(1 for y in anexo if y["tipo"] == "formula") + 1
        anexo.append({"tipo": "formula", "n": n, "seccion": seccion,
                      "texto": sin_marcado(x)})
        salida.append((0, AVISO_FORMULA.format(n=n)))

    salida: list[tuple[int, str]] = []
    anexo: list[dict] = []
    parrafo: list[str] = []
    en_codigo = False
    seccion = ""        # el último título de nivel 2, para ubicar el anexo
    codigo: list[str] = []
    en_tabla = False

    def cerrar() -> None:
        if parrafo:
            t = limpiar_linea(" ".join(parrafo))
            if t:
                salida.append((0, t if t.endswith((".", ":", "?", "!")) else t + "."))
            parrafo.clear()

    for cruda in md.split("\n"):
        s = cruda.strip()

        if s.startswith("```"):
            cerrar()
            if en_codigo:
                # Se cierra: un listado de más de una línea vale la pena
                # nombrarlo; uno de una sola es casi siempre una orden
                # suelta que el texto de al lado ya explica.
                cuerpo = [c for c in codigo if c.strip()]
                if len(cuerpo) > 1:
                    n = sum(1 for x in anexo if x["tipo"] == "listado") + 1
                    anexo.append({"tipo": "listado", "n": n, "seccion": seccion,
                                  "lineas": cuerpo})
                    salida.append((0, AVISO_CODIGO.format(n=n)))
                codigo = []
            en_codigo = not en_codigo
            continue
        if en_codigo:
            codigo.append(cruda.rstrip())
            continue

        # El «>» de una cita no se dice. Sin sacarlo, una fórmula citada
        # salía leída como «mayor que, mayor que» en el medio. Una línea
        # que era sólo «>» separa párrafos, igual que una vacía.
        if s.startswith(">"):
            s = re.sub(r"^>+\s*", "", s)
            if not s:
                cerrar()
                continue

        if not s:
            cerrar()
            continue

        # Tablas: la primera columna sola no se entiende y leer los pipes es
        # peor. Se saltean enteras, pero se avisa: si no, el párrafo anterior
        # queda colgado en «durante años se ha cumplido que:» y el que escucha
        # cree que se cortó el audio.
        if s.startswith("|"):
            cerrar()
            if not en_tabla:
                en_tabla = True
                # El encabezado identifica la tabla mejor que cualquier
                # título que uno le invente: son las columnas que tiene.
                # limpiar_linea() saca la negrita y el código de adentro
                # también: con strip(" *`") quedaba «IPL** , paralelismo…».
                cols = [sin_marcado(c).strip(" .") for c in s.strip("|").split("|")]
                cols = [c for c in cols if c]
                n = sum(1 for x in anexo if x["tipo"] == "tabla") + 1
                anexo.append({"tipo": "tabla", "n": n, "seccion": seccion,
                              "columnas": cols})
                salida.append((0, AVISO_TABLA.format(n=n)))
            continue

        en_tabla = False

        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            cerrar()
            t = limpiar_linea(m.group(2))
            if t:
                nivel = min(len(m.group(1)), 3)
                # El título MÁS CERCANO, sea de nivel 2 o de 3. Con sólo el
                # de nivel 2, las tres tablas de la comparación del DMA
                # decían las tres «en Ventajas y desventajas»: cierto, y
                # completamente inútil para encontrarlas.
                if nivel in (2, 3):
                    seccion = sin_marcado(m.group(2)).rstrip(".")
                salida.append((nivel, t.rstrip(".") + "."))
            continue

        # Admoniciones y pestañas de MkDocs: se anuncia la etiqueta y el
        # cuerpo indentado sigue como texto normal.
        m = re.match(r'^(?:!!!|\?\?\?\+?)\s+\w+(?:\s+"([^"]*)")?\s*$', s)
        if m:
            cerrar()
            if m.group(1):
                salida.append((3, limpiar_linea(m.group(1)).rstrip(".") + "."))
            continue
        m = re.match(r'^===\s+"([^"]*)"\s*$', s)
        if m:
            cerrar()
            salida.append((3, limpiar_linea(m.group(1)).rstrip(".") + "."))
            continue

        # Ítems de lista: cada uno es su propia frase, pero NO se emite acá.
        #
        # Se cierra lo anterior y el ítem ABRE un párrafo nuevo, así sus
        # líneas de continuación se le pegan. Emitirlo en el acto era un
        # error que se escuchaba: las fichas vienen cortadas a 79 columnas y
        # un ítem largo ocupa dos líneas, así que «un **pedido de /
        # interrupción**» se leía como dos frases —«un pedido de.» y
        # «interrupción.»— y encima con los asteriscos adentro, porque una
        # negrita partida al medio ya no matchea. Es la misma trampa que en
        # rico() de gen_diagramas.py.
        m = re.match(r"^(?:[-*+]|\d+[.)])\s+(.*)$", s)
        if m:
            cerrar()
            # Ojo: acá NO se chequea si es fórmula. Un ítem largo viene
            # partido en dos líneas y ésta es sólo la primera: mandarla
            # al anexo se comería la continuación.
            cuerpo = m.group(1).strip()
            if cuerpo:
                parrafo.append(cuerpo)
            continue

        if s.startswith("<"):            # HTML suelto
            cerrar()
            continue

        if es_formula(s):
            cerrar()
            a_formula(s)
            continue

        parrafo.append(s)

    cerrar()
    return salida, anexo


# --------------------------------------------------------------------------
# Síntesis
# --------------------------------------------------------------------------

def ffmpeg() -> str:
    propio = RAIZ.parent / "motor-animaciones" / "node_modules" / "ffmpeg-static" / "ffmpeg.exe"
    if propio.exists():
        return str(propio)
    hallado = shutil.which("ffmpeg")
    if not hallado:
        raise SystemExit(
            "ERROR  no hay ffmpeg. Instalalo, poné FFMPEG en el PATH, o corré "
            "`npm install` en ../motor-animaciones, que trae ffmpeg-static."
        )
    return hallado


def sintetizar(voz, segs: list[tuple[int, str]], wav_destino: Path) -> list[dict]:
    """Escribe el WAV completo y devuelve los capítulos con su segundo."""
    from piper import SynthesisConfig

    cfg = SynthesisConfig(length_scale=1.0)
    capitulos: list[dict] = []
    muestras = 0
    hz = None

    with wave.open(str(wav_destino), "wb") as salida:
        listo = False
        for nivel, texto in segs:
            # Cada segmento se sintetiza aparte para saber dónde cae: así se
            # puede saltar directo a una sección desde el reproductor.
            trozos = list(voz.synthesize(texto, syn_config=cfg))
            if not trozos:
                continue
            if not listo:
                hz = trozos[0].sample_rate
                salida.setnchannels(trozos[0].sample_channels)
                salida.setsampwidth(trozos[0].sample_width)
                salida.setframerate(hz)
                listo = True

            if nivel in (1, 2):
                capitulos.append({"t": round(muestras / hz, 2), "titulo": texto.rstrip(".")})

            for ch in trozos:
                salida.writeframes(ch.audio_int16_bytes)
                muestras += len(ch.audio_int16_bytes) // (ch.sample_width * ch.sample_channels)

            silencio = int(hz * PAUSA.get(nivel, PAUSA[0]))
            salida.writeframes(b"\x00\x00" * silencio)
            muestras += silencio

    return capitulos


def duracion(mp3: Path) -> int:
    """Segundos de un MP3, preguntándole a ffprobe/ffmpeg."""
    r = subprocess.run(
        [ffmpeg(), "-i", str(mp3), "-f", "null", "-"],
        capture_output=True, text=True, errors="replace",
    )
    m = re.findall(r"time=(\d+):(\d+):(\d+)", r.stderr)
    if not m:
        return 0
    h, mi, s = m[-1]
    return int(h) * 3600 + int(mi) * 60 + int(s)


def a_mp3(wav: Path, mp3: Path) -> None:
    subprocess.run(
        [ffmpeg(), "-y", "-loglevel", "error", "-i", str(wav),
         "-ac", "1", "-b:a", BITRATE, str(mp3)],
        check=True,
    )


# --------------------------------------------------------------------------
# El reproductor dentro de la ficha
# --------------------------------------------------------------------------

def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def ancla(x: dict) -> str:
    """El id que va a tener en la página lo que el anexo nombra."""
    return f"ac-{x['tipo']}-{x['n']}"


def anexo_html(anexo: list[dict], slug: str, aqui: bool = True) -> str:
    """El anexo: lo que el audio NO pudo leer, numerado y ENLAZADO.

    Es la otra mitad de «Ver la tabla 3 en el anexo». Escuchando, el
    número sólo sirve si hay dónde mirarlo, así que cada entrada es un
    link que lleva a la tabla de verdad.

    El id al que apunta **no está en el HTML**: se lo pone `audio.js` al
    cargar, buscando la tabla por sus encabezados y la fórmula por su
    texto. Se hace así y no escribiendo anclas dentro de la ficha por dos
    razones: no hay que mutar el contenido en veinte lugares por tema, y
    la numeración NO coincide con el orden de los `<table>` del DOM —el
    cronograma del cauce es un diagrama dibujado como tabla, que el audio
    saltea y el navegador cuenta igual—. Buscando por contenido eso no
    importa.

    `aqui` distingue los dos lugares donde sale el anexo: dentro de la
    ficha el link es un `#ancla`; en la página del audiolibro, que no
    tiene las tablas, va a la ficha y después al ancla.
    """
    if not anexo:
        return ""
    filas = []
    for x in anexo:
        if x["tipo"] == "tabla":
            que = " · ".join(esc(c) for c in x["columnas"])
            etiqueta = f"Tabla {x['n']}"
        elif x["tipo"] == "formula":
            que = f"<code>{esc(x['texto'])}</code>"
            etiqueta = f"Fórmula {x['n']}"
        else:
            que = f"{len(x['lineas'])} líneas de código"
            etiqueta = f"Listado {x['n']}"
        donde = f'<span class="audio__donde">{esc(x["seccion"])}</span>' \
            if x.get("seccion") else ""
        destino = f"#{ancla(x)}" if aqui \
            else f"{base_del_config()}/temas/{slug}/#{ancla(x)}"
        filas.append(
            f'<li><a class="audio__nx" href="{destino}">{etiqueta}</a>'
            f'<span class="audio__que">{que}</span>{donde}</li>'
        )
    n = len(anexo)
    cuenta = "1 cosa" if n == 1 else f"{n} cosas"
    return (
        '<details class="audio__anexo">'
        f"<summary><strong>Anexo</strong> <span>lo que el audio no puede leer "
        f"({cuenta})</span></summary>"
        f'<ol class="audio__lista">{"".join(filas)}</ol>'
        "</details>"
    )


def buscadores(anexo: list[dict]) -> list[dict]:
    """Con qué encontrar en la página cada cosa del anexo.

    Viaja en el JSON del reproductor. Es lo mínimo para identificarla:
    los encabezados de una tabla, el texto de una fórmula, la primera
    línea de un listado.
    """
    out = []
    for x in anexo:
        d = {"id": ancla(x), "tipo": x["tipo"]}
        if x["tipo"] == "tabla":
            d["cols"] = x["columnas"]
        elif x["tipo"] == "formula":
            d["texto"] = x["texto"]
        else:
            d["texto"] = next((l.strip() for l in x["lineas"] if l.strip()), "")
        out.append(d)
    return out


def reproductor(slug: str, dur: int, capitulos: list[dict],
                anexo: list[dict] | None = None, aqui: bool = True) -> str:
    """HTML del reproductor. Los capítulos van embebidos, como los widgets.

    En una sola línea: una línea en blanco adentro de un bloque de HTML hace
    que el procesador de markdown vuelva a modo markdown.
    """
    mm, ss = divmod(dur, 60)
    datos = json.dumps({"slug": slug, "capitulos": capitulos,
                        "anexo": buscadores(anexo or [])}, ensure_ascii=False)
    return (
        f'<div class="audio" data-slug="{slug}">'
        f'<p class="audio__cab"><strong>Escuchar esta ficha</strong>'
        f'<span class="audio__dur">{mm}:{ss:02d}</span></p>'
        f'<audio class="audio__el" controls preload="none" '
        f'src="{base_del_config()}/audio/{slug}.mp3"></audio>'
        f'<script type="application/json" class="audio__datos">{datos}</script>'
        + anexo_html(anexo or [], slug, aqui)
        + "</div>"
    )


def inyectar(slug: str, html: str | None) -> bool:
    """Pone (o saca) el reproductor arriba de todo, después del título."""
    ruta = TEMAS / f"{slug}.md"
    texto = original = ruta.read_text(encoding="utf-8")
    texto = BLOQUE.sub("", texto)

    if html is not None:
        bloque = f"{INICIO.format(slug)}\n{html}\n{FIN.format(slug)}\n"
        # Va justo debajo del título de la página: es lo primero que se ve si
        # lo que se quiere es escuchar en vez de leer.
        m = re.search(r"^# .*$", texto, re.MULTILINE)
        if not m:
            print(f"AVISO  {slug}.md no tiene título de nivel 1", file=sys.stderr)
            return False
        corte = m.end()
        # El "\n" de atrás NO es cosmético: un bloque de HTML en markdown
        # termina en una línea en blanco. Sin ella, el «## Definición» que
        # viene abajo queda DENTRO del bloque y se publica como texto crudo.
        # Ya pasó.
        texto = texto[:corte] + "\n\n" + bloque + "\n" + texto[corte:].lstrip("\n")

    if texto != original:
        ruta.write_text(texto, encoding="utf-8")
        return True
    return False


def pagina(temas: list[tuple[str, str, int, list[dict], list[dict]]]) -> None:
    """Escribe docs/audio.md: el audiolibro entero en una sola página.

    Es para escuchar de corrido, yendo a la facultad: con los 11 temas en fila
    no hay que entrar tema por tema. Está GENERADA: no editarla a mano.
    """
    total = sum(d for _, _, d, _, _ in temas)
    th, tm = divmod(total // 60, 60)

    lineas = [
        "# Audiolibro",
        "",
        "Las **11 fichas leídas en voz alta**, para escuchar yendo a la "
        f"facultad. En total son **{th} h {tm:02d} min**.",
        "",
        '!!! info "Cómo está hecho"',
        "    La voz es **Piper** (`es_AR-daniela-high`), que corre en la",
        "    máquina y no manda el texto a ningún servidor. Es **la ficha",
        "    leída, no un resumen**: no se reescribió ni se condensó nada.",
        "",
        "    Lo que no se puede leer en voz alta se saltea y se avisa. Las",
        "    **tablas** y los **listados de código** van **numerados**: el",
        "    audio dice «ver la tabla 3 en el anexo» y el **anexo** de abajo",
        "    del reproductor dice qué es cada una y en qué sección está.",
        "    Los **diagramas sí se narran**, desde `data/diagramas.yml`.",
        "",
        "    Cada reproductor recuerda dónde quedaste, tiene **velocidad**",
        "    (hasta 2×) y **salto por capítulo**.",
        "",
    ]
    for slug, titulo, dur, caps, anexo in temas:
        lineas += [
            f"## {titulo}",
            "",
            INICIO.format(slug),
            reproductor(slug, dur, caps, anexo, aqui=False),
            FIN.format(slug),
            "",
            f"[Ver la ficha escrita](temas/{slug}.md)",
            "",
        ]
    (RAIZ / "docs" / "audio.md").write_text("\n".join(lineas), encoding="utf-8")


def titulo_de(ruta: Path) -> str:
    m = re.search(r"^# (.*)$", ruta.read_text(encoding="utf-8"), re.M)
    return m.group(1).strip() if m else ruta.stem


# --------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tema", help="un solo tema, por su slug")
    ap.add_argument("--forzar", action="store_true", help="regenerar aunque no haya cambiado")
    ap.add_argument("--solo-texto", action="store_true", help="mostrar qué se leería y salir")
    ap.add_argument("--quitar", action="store_true", help="sacar los reproductores de las fichas")
    args = ap.parse_args()

    # index.md es el listado de las 11 fichas, no material: no se narra.
    fichas = [f for f in sorted(TEMAS.glob("*.md")) if f.stem != "index"]
    if args.tema:
        fichas = [f for f in fichas if f.stem == args.tema]
        if not fichas:
            print(f"ERROR  no existe docs/temas/{args.tema}.md", file=sys.stderr)
            return 1

    if args.quitar:
        n = sum(inyectar(f.stem, None) for f in fichas)
        # docs/audio.md es la página generada: sin reproductores no queda nada.
        pag = RAIZ / "docs" / "audio.md"
        if not args.tema and pag.exists():
            pag.unlink()
            print("   - docs/audio.md borrada (acordate de sacarla del nav)")
        print(f"OK  reproductores quitados de {n} ficha(s)")
        return 0

    if args.solo_texto:
        for f in fichas:
            segs, anexo = segmentos(f.read_text(encoding="utf-8"))
            pal = sum(len(t.split()) for _, t in segs)
            print(f"\n=== {f.stem} — {len(segs)} segmentos, {pal} palabras "
                  f"(~{pal / 150:.0f} min) · anexo: {len(anexo)}")
            for nivel, t in segs[:8]:
                print(f"  [{nivel}] {t[:100]}")
            for x in anexo:
                que = (" · ".join(x["columnas"]) if x["tipo"] == "tabla"
                       else x["texto"] if x["tipo"] == "formula"
                       else f'{len(x["lineas"])} líneas')
                print(f"  ANEXO {x['tipo']} {x['n']}: {que[:80]}")
        return 0

    if not VOZ.exists():
        print(
            f"ERROR  falta la voz en {VOZ}\n"
            "       Bajala de huggingface.co/rhasspy/piper-voices "
            "(es/es_AR/daniela/high) o apuntá VOZ_PIPER al .onnx.",
            file=sys.stderr,
        )
        return 1

    SALIDA.mkdir(parents=True, exist_ok=True)

    # El modelo pesa 114 MB y tarda unos segundos en cargar: se carga UNA vez
    # para todos los temas, no una por segmento.
    from piper import PiperVoice
    print(f"Cargando la voz {VOZ.name}…")
    voz = PiperVoice.load(str(VOZ))

    hechos = 0
    todos: list[tuple[str, str, int, list[dict], list[dict]]] = []
    for f in fichas:
        slug = f.stem
        segs, anexo = segmentos(f.read_text(encoding="utf-8"))
        if not segs:
            continue

        # La firma es SÓLO lo que se dice. El anexo queda afuera a
        # propósito: su numeración ya viaja dentro de los segmentos («Ver
        # la tabla 3 en el anexo»), y lo demás —las columnas, la sección—
        # es texto impreso que no cambia un solo segundo de audio.
        # Metiéndolo, retocar un título obligaba a resintetizar 3 h 30.
        firma = hashlib.sha256(
            "\n".join(f"{n}|{t}" for n, t in segs).encode("utf-8")
        ).hexdigest()
        hsh = SALIDA / f"{slug}.sha"
        mp3 = SALIDA / f"{slug}.mp3"

        if not args.forzar and mp3.exists() and hsh.exists() \
                and hsh.read_text(encoding="utf-8").strip() == firma:
            caps = json.loads((SALIDA / f"{slug}.json").read_text(encoding="utf-8"))
            if isinstance(caps, dict):
                caps = caps.get("capitulos", [])
            dur = duracion(mp3)
            # Se reinyecta igual aunque el audio no haya cambiado: si no,
            # tocar el HTML del reproductor obligaría a sintetizar de nuevo
            # las 3 h 30 para que el cambio llegue a las fichas.
            inyectar(slug, reproductor(slug, dur, caps, anexo))
            todos.append((slug, titulo_de(f), dur, caps, anexo))
            print(f"  = {slug} (audio sin cambios, reproductor al día)")
            continue

        pal = sum(len(t.split()) for _, t in segs)
        print(f"  → {slug}: {pal} palabras…", end=" ", flush=True)

        wav = SALIDA / f"{slug}.wav"
        capitulos = sintetizar(voz, segs, wav)
        with wave.open(str(wav)) as w:
            dur = int(w.getnframes() / w.getframerate())
        a_mp3(wav, mp3)
        wav.unlink()

        (SALIDA / f"{slug}.json").write_text(
            json.dumps({"capitulos": capitulos, "anexo": anexo},
                       ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        hsh.write_text(firma + "\n", encoding="utf-8")

        inyectar(slug, reproductor(slug, dur, capitulos, anexo))
        todos.append((slug, titulo_de(f), dur, capitulos, anexo))
        hechos += 1
        print(f"{dur // 60}:{dur % 60:02d} · {mp3.stat().st_size // 1024} KB "
              f"· {len(capitulos)} capítulos")

    # La página con todo junto sólo tiene sentido completa: si se corrió con
    # --tema faltarían los otros 10 y quedaría peor que no tenerla.
    if not args.tema and todos:
        pagina(todos)
        print(f"   + docs/audio.md con los {len(todos)} temas")

    print(f"OK  {hechos} tema(s) generados en web/public/audio/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
