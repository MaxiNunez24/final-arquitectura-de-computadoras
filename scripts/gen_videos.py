#!/usr/bin/env python3
"""Graba un video narrado por cada animación.

Las animaciones ya están en el sitio y se miran ahí. Esto hace, además, un
**MP4 con voz** de cada una, para verlas en el celular sin abrir el sitio,
mandarlas por mensaje o mirarlas en el colectivo.

CÓMO FUNCIONA. `motor-animaciones` graba cuadro por cuadro (no la pantalla:
pone la escena en cada instante y le saca una foto), así que sale perfecto
aunque la máquina esté ocupada. Necesita una página con la escena sola, sin
el Starlight alrededor: este script la escribe en `web/public/video/`, que
el propio sitio sirve.

    python3 scripts/gen_videos.py                 # todas las que falten
    python3 scripts/gen_videos.py --escena cauce-nanomips
    python3 scripts/gen_videos.py --forzar        # rehacer todo
    python3 scripts/gen_videos.py --solo-paginas  # sin grabar
    python3 scripts/gen_videos.py --quitar

HACE FALTA que el sitio esté servido. Por omisión usa
`http://localhost:4321`, que es lo que levanta `.claude/launch.json`. Con
`npm run build` + `npm run preview` alcanza.

LA VOZ es la misma Piper `es_AR-daniela-high` del audiolibro, así que el
audio del sitio y el de los videos suenan igual. Corre en la máquina.

EN MODO VIDEO LAS PREGUNTAS NO FRENAN: quedan como cartel durante su tramo y
el paso siguiente dice la respuesta. Por eso el atributo `video` en la
etiqueta. Sin él, la grabación se colgaría esperando una respuesta que nadie
va a dar.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

for _f in (sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

RAIZ = Path(__file__).resolve().parent.parent
PUBLICO = RAIZ / "web" / "public"
PAGINAS = PUBLICO / "video"
SALIDA = PUBLICO / "video"
MOTOR = RAIZ.parent / "motor-animaciones"

# escena -> (archivo de escenas/, título que va en el video)
ESCENAS = {
    "cache-correspondencias": ("memoria-cache", "Las 3 correspondencias de caché"),
    "pic-dialogo": ("interrupciones", "El diálogo entre el PIC y la CPU"),
    "es-tres-tecnicas": ("entrada-salida", "Las 3 técnicas de gestión de la E/S"),
    "cauce-nanomips": ("segmentacion", "El cauce de 5 etapas y el adelantamiento"),
    "superescalar-comparacion": ("superescalares",
                                 "Segmentada, supersegmentada y superescalar"),
    "flynn-taxonomia": ("paralelismo", "La taxonomía de Flynn"),
    "ventana-registros": ("risc-cisc", "La ventana de registros del RISC"),
    "pila-subrutinas": ("von-neumann-y-pila", "La pila, las subrutinas y los parámetros"),
}

PAGINA = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<style>
  html, body {{ margin: 0; padding: 0; background: #0d1117; color: #e6edf3;
    font-family: system-ui, "Segoe UI", sans-serif; }}
  motor-leccion {{ display: block; width: 100%; }}
</style>
</head>
<body>
<!-- Generada por scripts/gen_videos.py. No editar a mano.
     El atributo `video` es lo que hace que las preguntas NO frenen: quedan
     como cartel durante su tramo. Sin él la grabación se cuelga. -->
<motor-leccion escena="{escena}" video></motor-leccion>
<script src="{base}/motor.min.js"></script>
<script src="{base}/escenas/{archivo}.js"></script>
</body>
</html>
"""


def base_del_config() -> str:
    cfg = (RAIZ / "web" / "astro.config.mjs").read_text(encoding="utf-8")
    m = re.search(r"^const base = '([^']*)'", cfg, re.M)
    if not m:
        raise SystemExit("ERROR: no encontré `const base` en web/astro.config.mjs")
    return m.group(1).rstrip("/")


def escenas_registradas() -> set:
    """Las que astro.config.mjs carga de verdad. Grabar una que el sitio no
    carga daría un video en negro sin decir por qué."""
    cfg = (RAIZ / "web" / "astro.config.mjs").read_text(encoding="utf-8")
    m = re.search(r"^const ESCENAS = \[(.*?)\]", cfg, re.M | re.S)
    return set(re.findall(r"'([^']+)'", m.group(1))) if m else set()


def capitulos(escena: str) -> list[tuple[int, str]]:
    """Los capítulos que el motor dejó en el .descripcion.txt.

    Vienen como «0:15 Supersegmentada», una por línea, entre el título y
    el crédito de la voz. Son los `capitulo:` de la escena, así que salen
    del mismo archivo que la animación y no hay que escribirlos de nuevo.
    """
    f = SALIDA / f"{escena}.descripcion.txt"
    if not f.exists():
        return []
    out = []
    for linea in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d+):(\d{2})\s+(.+)$", linea.strip())
        if m:
            out.append((int(m.group(1)) * 60 + int(m.group(2)), m.group(3)))
    return out


def duracion(escena: str) -> int:
    """El último final del .srt. No es la duración exacta del mp4 —el video
    sigue un poco después del último subtítulo—, pero para una etiqueta de
    «cuánto dura» alcanza y no hace falta llamar a ffprobe."""
    f = SALIDA / f"{escena}.srt"
    if not f.exists():
        return 0
    ms = re.findall(r"--> (\d{2}):(\d{2}):(\d{2})", f.read_text(encoding="utf-8"))
    if not ms:
        return 0
    h, m, s = ms[-1]
    return int(h) * 3600 + int(m) * 60 + int(s)


def pagina() -> None:
    """Escribe docs/video.md: todos los videos en una página.

    Los videos son la misma animación que ya está en la ficha, pero
    grabada y narrada: sirven para ver en el celular sin tocar nada,
    yendo a la facultad. Está GENERADA: no editarla a mano.
    """
    base = base_del_config()
    hay = [(e, ESCENAS[e]) for e in ESCENAS if (SALIDA / f"{e}.mp4").exists()]
    if not hay:
        print("AVISO  no hay ningún .mp4 todavía: no escribo docs/video.md",
              file=sys.stderr)
        return

    total = sum(duracion(e) for e, _ in hay)
    lineas = [
        "# Videos",
        "",
        f"Las **{len(hay)} animaciones grabadas y narradas**, para mirar sin "
        "tocar nada. Son **las mismas que están en las fichas**: lo que cambia "
        "es que acá se reproducen solas y con voz.",
        "",
        '!!! info "Cómo están hechos"',
        "    La voz es **Piper** (`es_AR-daniela`), la misma del audiolibro, y",
        "    corre en la máquina. Cada video sale de su escena de",
        "    `web/public/escenas/`, así que **cada número que aparece tiene su",
        "    filmina citada dentro del dibujo**.",
        "",
        "    Tienen **subtítulos** (el botón CC del reproductor) y **capítulos**:",
        f"    tocá un tiempo de la lista y salta ahí. En total son **{total // 60} min**.",
        "",
    ]
    for escena, (ficha, titulo) in hay:
        d = duracion(escena)
        caps = capitulos(escena)
        vtt = (SALIDA / f"{escena}.vtt").exists()
        pista = (f'<track kind="captions" srclang="es" label="Español" default '
                 f'src="{base}/video/{escena}.vtt">') if vtt else ""
        saltos = "".join(
            f'<button type="button" class="vd__cap" data-t="{t}">'
            f'<span class="vd__t">{t // 60}:{t % 60:02d}</span> {nombre}</button>'
            for t, nombre in caps
        )
        lineas += [
            f"## {titulo}",
            "",
            f'<div class="vd" data-escena="{escena}">'
            f'<video class="vd__el" controls preload="none" playsinline '
            f'src="{base}/video/{escena}.mp4">{pista}</video>'
            + (f'<div class="vd__caps">{saltos}</div>' if saltos else "")
            + f'<p class="vd__pie">{d // 60}:{d % 60:02d}'
              f' · <a href="../temas/{ficha}/">ver la ficha de este tema</a></p>'
            + "</div>",
            "",
        ]
    lineas += [
        "---",
        "",
        "Voz: **Piper**, `es_AR-daniela` (datos de OpenSLR 61, CC BY-SA 4.0).",
        "",
    ]
    (RAIZ / "docs" / "video.md").write_text("\n".join(lineas), encoding="utf-8")
    print(f"   + docs/video.md ({len(hay)} videos, {total // 60} min)")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--escena", help="grabar sólo ésta")
    ap.add_argument("--forzar", action="store_true", help="rehacer las que ya están")
    ap.add_argument("--solo-paginas", action="store_true",
                    help="escribir las páginas y no grabar")
    ap.add_argument("--quitar", action="store_true", help="borrar páginas y videos")
    ap.add_argument("--solo-pagina", action="store_true",
                    help="rehacer docs/video.md con lo que ya esté grabado")
    ap.add_argument("--host", default="http://localhost:4321")
    ap.add_argument("--ancho", type=int, default=1280)
    ap.add_argument("--alto", type=int, default=720)
    args = ap.parse_args()

    if args.quitar:
        if PAGINAS.exists():
            shutil.rmtree(PAGINAS)
            print(f"   - {PAGINAS.relative_to(RAIZ)}")
        pag = RAIZ / "docs" / "video.md"
        if pag.exists():
            pag.unlink()
            print("   - docs/video.md (acordate de sacarla del nav)")
        print("OK  borrado")
        return

    if args.solo_pagina:
        pagina()
        return

    base = base_del_config()
    cargadas = escenas_registradas()
    PAGINAS.mkdir(parents=True, exist_ok=True)

    pedidas = [args.escena] if args.escena else list(ESCENAS)
    hechos, saltados, fallados = 0, 0, []

    for escena in pedidas:
        if escena not in ESCENAS:
            print(f"AVISO  {escena} no está en ESCENAS", file=sys.stderr)
            continue
        archivo, titulo = ESCENAS[escena]
        if not (PUBLICO / "escenas" / f"{archivo}.js").exists():
            print(f"  · {escena}: todavía no existe escenas/{archivo}.js")
            continue
        if archivo not in cargadas:
            print(f"AVISO  {archivo} no está en ESCENAS de astro.config.mjs",
                  file=sys.stderr)
            continue

        pag = PAGINAS / f"{escena}.html"
        pag.write_text(PAGINA.format(titulo=titulo, escena=escena,
                                     archivo=archivo, base=base), encoding="utf-8")
        if args.solo_paginas:
            print(f"   + {pag.relative_to(RAIZ)}")
            continue

        mp4 = SALIDA / f"{escena}.mp4"
        if mp4.exists() and not args.forzar:
            print(f"  = {escena} (ya está)")
            saltados += 1
            continue

        print(f"  → {escena}: grabando…", flush=True)
        cmd = [
            "node", "herramientas/video.js",
            "--base", f"{args.host}{base}",
            "--url", f"video/{escena}.html",
            "--salida", str(mp4),
            "--ancho", str(args.ancho), "--alto", str(args.alto),
            "--narrar", "--subtitulos", "srt",
        ]
        r = subprocess.run(cmd, cwd=MOTOR, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if r.returncode != 0 or not mp4.exists():
            cola = (r.stderr or r.stdout or "").strip().splitlines()[-4:]
            print(f"    FALLÓ: {' / '.join(cola)}", file=sys.stderr)
            fallados.append(escena)
            continue
        kb = mp4.stat().st_size // 1024
        print(f"    {kb} KB")
        hechos += 1

    if args.solo_paginas:
        print(f"OK  {len(pedidas)} página(s)")
        return
    pagina()
    print(f"OK  {hechos} grabado(s) · {saltados} ya estaban · {len(fallados)} fallaron")
    if fallados:
        print("   fallaron: " + ", ".join(fallados), file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
