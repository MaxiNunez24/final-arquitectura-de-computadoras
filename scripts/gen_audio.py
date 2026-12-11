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
PRONUNCIACION = [
    (r"\bE/S\b", "entrada salida"),
    (r"\bn\.º\b", "número"),
    (r"\bN\.º\b", "Número"),
    (r"\bnº\b", "número"),
    (r"×", " por "),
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
]

# Lo único que el audio dice y la ficha no: avisa que ahí va una tabla, que no
# se puede leer en voz alta. Es una señal de navegación, no contenido.
AVISO_TABLA = "Acá va una tabla: está en la ficha."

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

def limpiar_linea(t: str) -> str:
    """Saca el marcado de una línea y la deja como se dice."""
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)       # imágenes: no se leen
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)   # links: queda el texto
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"\*(.+?)\*", r"\1", t)
    t = re.sub(r"`([^`]*)`", r"\1", t)
    t = re.sub(r"<[^>]+>", "", t)                    # cualquier etiqueta suelta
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


def segmentos(md: str) -> list[tuple[int, str]]:
    """Devuelve (nivel, texto) de lo que se lee, en orden.

    nivel 1/2/3 son los títulos —sirven para los capítulos y para la pausa—;
    0 es texto corrido.

    Se saltea: los bloques generados, el código, las tablas, el HTML y los
    pies de fuente. Nada de eso se puede decir en voz alta de forma útil:
    una tabla leída de corrido no se entiende, y las rutas de los PDF menos.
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

    salida: list[tuple[int, str]] = []
    parrafo: list[str] = []
    en_codigo = False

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
            en_codigo = not en_codigo
            continue
        if en_codigo:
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
            if not salida or salida[-1][1] != AVISO_TABLA:
                salida.append((0, AVISO_TABLA))
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            cerrar()
            t = limpiar_linea(m.group(2))
            if t:
                salida.append((min(len(m.group(1)), 3), t.rstrip(".") + "."))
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

        # Ítems de lista: cada uno es su propia frase.
        m = re.match(r"^(?:[-*+]|\d+[.)])\s+(.*)$", s)
        if m:
            cerrar()
            t = limpiar_linea(m.group(1))
            if t:
                salida.append((0, t if t.endswith((".", ":", "?", "!")) else t + "."))
            continue

        if s.startswith("<"):            # HTML suelto
            cerrar()
            continue

        parrafo.append(s)

    cerrar()
    return salida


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

def reproductor(slug: str, dur: int, capitulos: list[dict]) -> str:
    """HTML del reproductor. Los capítulos van embebidos, como los widgets.

    En una sola línea: una línea en blanco adentro de un bloque de HTML hace
    que el procesador de markdown vuelva a modo markdown.
    """
    mm, ss = divmod(dur, 60)
    datos = json.dumps({"slug": slug, "capitulos": capitulos}, ensure_ascii=False)
    return (
        f'<div class="audio" data-slug="{slug}">'
        f'<p class="audio__cab"><strong>Escuchar esta ficha</strong>'
        f'<span class="audio__dur">{mm}:{ss:02d}</span></p>'
        f'<audio class="audio__el" controls preload="none" '
        f'src="{base_del_config()}/audio/{slug}.mp3"></audio>'
        f'<script type="application/json" class="audio__datos">{datos}</script>'
        "</div>"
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


def pagina(temas: list[tuple[str, str, int, list[dict]]]) -> None:
    """Escribe docs/audio.md: el audiolibro entero en una sola página.

    Es para escuchar de corrido, yendo a la facultad: con los 11 temas en fila
    no hay que entrar tema por tema. Está GENERADA: no editarla a mano.
    """
    total = sum(d for _, _, d, _ in temas)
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
        "    Lo que no se puede leer en voz alta se saltea y se avisa: las",
        "    **tablas**, los **widgets de práctica** y los **pies de fuente**.",
        "    Los **diagramas sí se narran**, desde `data/diagramas.yml`.",
        "",
        "    Cada reproductor recuerda dónde quedaste, tiene **velocidad**",
        "    (hasta 2×) y **salto por capítulo**.",
        "",
    ]
    for slug, titulo, dur, caps in temas:
        lineas += [
            f"## {titulo}",
            "",
            INICIO.format(slug),
            reproductor(slug, dur, caps),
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
            segs = segmentos(f.read_text(encoding="utf-8"))
            pal = sum(len(t.split()) for _, t in segs)
            print(f"\n=== {f.stem} — {len(segs)} segmentos, {pal} palabras "
                  f"(~{pal / 150:.0f} min)")
            for nivel, t in segs[:8]:
                print(f"  [{nivel}] {t[:100]}")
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
    todos: list[tuple[str, str, int, list[dict]]] = []
    for f in fichas:
        slug = f.stem
        segs = segmentos(f.read_text(encoding="utf-8"))
        if not segs:
            continue

        firma = hashlib.sha256(
            "\n".join(f"{n}|{t}" for n, t in segs).encode("utf-8")
        ).hexdigest()
        hsh = SALIDA / f"{slug}.sha"
        mp3 = SALIDA / f"{slug}.mp3"

        if not args.forzar and mp3.exists() and hsh.exists() \
                and hsh.read_text(encoding="utf-8").strip() == firma:
            caps = json.loads((SALIDA / f"{slug}.json").read_text(encoding="utf-8"))
            dur = duracion(mp3)
            # Se reinyecta igual aunque el audio no haya cambiado: si no,
            # tocar el HTML del reproductor obligaría a sintetizar de nuevo
            # las 3 h 45 para que el cambio llegue a las fichas.
            inyectar(slug, reproductor(slug, dur, caps))
            todos.append((slug, titulo_de(f), dur, caps))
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
            json.dumps(capitulos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        hsh.write_text(firma + "\n", encoding="utf-8")

        inyectar(slug, reproductor(slug, dur, capitulos))
        todos.append((slug, titulo_de(f), dur, capitulos))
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
