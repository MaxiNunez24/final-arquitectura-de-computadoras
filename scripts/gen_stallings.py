#!/usr/bin/env python3
"""Mapa de lectura de Stallings: qué capítulo y qué páginas cubren cada ficha.

Escribe dos cosas desde `data/stallings.yml`:

  1. `docs/stallings.md`, la página con los 11 temas y sus capítulos.
  2. Un bloque plegado dentro de cada ficha de `docs/temas/`, entre
     `<!-- stallings:inicio slug -->` y `<!-- stallings:fin slug -->`.

Es idempotente y tiene `--quitar` como inverso exacto, igual que
`gen_inline.py` y `gen_diagramas.py`.

POR QUÉ EXISTE. Stallings es el texto base declarado por la cátedra: es donde
se defiende una respuesta. Pero son 800 páginas y el final es en días, así
que leerlo de punta a punta no es una opción. Esto dice qué leer y en qué
orden.

LA REGLA NÚMERO UNO RIGE IGUAL. Acá no se transcribe ni se resume una sola
línea del libro: se emiten números de capítulo, títulos de sección tal como
los trae el índice del propio libro, y páginas. **La jerarquía de fuentes no
cambia**: las fichas siguen escritas desde las filminas, y lo que viene del
libro sigue señalado con su aviso donde ya lo estaba.

Uso:
    python3 scripts/gen_stallings.py
    python3 scripts/gen_stallings.py --quitar
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

for _f in (sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "data" / "stallings.yml"
TEMAS = RAIZ / "docs" / "temas"
PAGINA = RAIZ / "docs" / "stallings.md"

INICIO = "<!-- stallings:inicio {} -->"
FIN = "<!-- stallings:fin {} -->"
BLOQUE = re.compile(
    r"\n*<!-- stallings:inicio [a-z0-9-]+ -->.*?<!-- stallings:fin [a-z0-9-]+ -->\n*",
    re.S,
)


def linea(texto: str) -> str:
    """Markdown en línea: **negrita**, *itálica*, `código`.

    Las líneas vienen cortadas a 79 columnas desde el YAML y una negrita
    puede cruzar el corte, así que el texto llega ya unido (los `>-` de YAML
    hacen eso) y acá sólo se convierte.
    """
    t = texto.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\w)", r"<em>\1</em>", t)
    return t


def capitulo_html(c: dict) -> str:
    """Un capítulo: encabezado con páginas, sus secciones y la nota."""
    secs = "".join(
        f'<li><span class="st__num">{linea(str(s["num"]))}</span>'
        f'<span class="st__t">{linea(str(s["t"]))}</span>'
        f'<span class="st__p">p.&nbsp;{s["p"]}</span></li>'
        for s in (c.get("secciones") or [])
    )
    nota = f'<p class="st__nota">{linea(str(c["nota"]))}</p>' if c.get("nota") else ""
    return (
        '<div class="st__cap">'
        f'<p class="st__cab"><span class="st__cn">Cap. {c["n"]}</span>'
        f'<span class="st__ct">{linea(str(c["titulo"]))}</span>'
        f'<span class="st__cp">pp. {str(c["paginas"]).replace("-", "–")}</span></p>'
        + (f'<ul class="st__secs">{secs}</ul>' if secs else "")
        + nota
        + "</div>"
    )


def tema_html(slug: str, t: dict, con_titulo: bool = False) -> str:
    """El bloque de un tema. Todo en UNA línea: una línea en blanco adentro
    devolvería el procesador de markdown a modo markdown y metería un <p>."""
    caps = "".join(capitulo_html(c) for c in (t.get("capitulos") or []))
    ojo = f'<p class="st__ojo">{linea(str(t["ojo"]))}</p>' if t.get("ojo") else ""
    titulo = ""
    if con_titulo:
        titulo = f'<p class="st__tema">{slug}</p>'
    return f'<section class="st" data-tema="{slug}">{titulo}{caps}{ojo}</section>'


def plegable(slug: str, t: dict) -> str:
    """En la ficha va plegado: el que lee la ficha no necesariamente tiene el
    libro al lado, y abierto empujaría el contenido hacia abajo."""
    n = sum(1 for _ in (t.get("capitulos") or []))
    cuenta = "1 capítulo" if n == 1 else f"{n} capítulos"
    return (
        '<details class="st__det">'
        f"<summary><strong>Dónde leer esto en Stallings</strong> "
        f"<span>({cuenta})</span></summary>"
        + tema_html(slug, t)
        + "</details>"
    )


def inyectar(slug: str, bloque: str, quitar: bool = False) -> bool:
    f = TEMAS / f"{slug}.md"
    if not f.exists():
        print(f"AVISO  no existe {f.name}", file=sys.stderr)
        return False
    texto = original = f.read_text(encoding="utf-8")
    texto = BLOQUE.sub("\n\n", texto)
    if not quitar:
        envuelto = INICIO.format(slug) + "\n" + bloque + "\n" + FIN.format(slug) + "\n"
        # Va al FINAL de la ficha, antes de nada si no hay nada: es material
        # de consulta, no de lectura corrida.
        texto = texto.rstrip("\n") + "\n\n" + envuelto
    texto = re.sub(r"\n{3,}", "\n\n", texto).rstrip("\n") + "\n"
    if texto != original:
        f.write_text(texto, encoding="utf-8")
        return True
    return False


def pagina(datos: dict, quitar: bool = False) -> None:
    if quitar:
        if PAGINA.exists():
            PAGINA.unlink()
            print(f"   - {PAGINA.relative_to(RAIZ)}")
        return
    meta = datos.get("meta") or {}
    temas = datos["temas"]
    lin = [
        "# Qué leer de Stallings",
        "",
        f"*Organización y arquitectura de computadores*, **{meta.get('edicion', '')}**.",
        "Es el **texto base declarado por la cátedra**: es donde se defiende una",
        "respuesta. Son 800 páginas, así que acá está **qué leer para cada tema**",
        "y en qué orden, con la página impresa.",
        "",
        '!!! warning "Esto NO reemplaza a las filminas"',
        "    Las 11 fichas están escritas **desde las teorías de cátedra**, que",
        "    es lo que se dio en clase y lo que el final evalúa. Stallings entra",
        "    donde las filminas nombran algo y no lo desarrollan, y en esos",
        "    casos la ficha lo dice. Este mapa es para **leer el libro en orden",
        "    útil**, no para reemplazar lo otro.",
        "",
        '!!! tip "Las páginas son las IMPRESAS, no las del PDF"',
        f"    El desfase es de **{meta.get('desfase_pdf', 22)}**: la página impresa 80 es la"
        f" {80 + int(meta.get('desfase_pdf', 22))} del PDF.",
        "",
    ]
    for slug, t in temas.items():
        f = TEMAS / f"{slug}.md"
        titulo = slug
        if f.exists():
            m = re.search(r"^#\s+(.+)$", f.read_text(encoding="utf-8"), re.M)
            if m:
                titulo = m.group(1).strip()
        lin += [f"## {titulo}", "", tema_html(slug, t), "",
                f"[Ir a la ficha](temas/{slug}.md)", ""]
    PAGINA.write_text("\n".join(lin), encoding="utf-8")
    print(f"   + {PAGINA.relative_to(RAIZ)} con los {len(temas)} temas")


def validar(datos: dict) -> None:
    fallas = []
    temas = datos.get("temas") or {}
    for slug, t in temas.items():
        if not (TEMAS / f"{slug}.md").exists():
            fallas.append(f"{slug}: no hay docs/temas/{slug}.md")
        caps = t.get("capitulos") or []
        if not caps:
            fallas.append(f"{slug}: sin capítulos")
        for c in caps:
            for campo in ("n", "titulo", "paginas"):
                if campo not in c:
                    fallas.append(f"{slug} cap {c.get('n', '?')}: falta `{campo}`")
            m = re.fullmatch(r"(\d+)-(\d+)", str(c.get("paginas", "")))
            if not m:
                fallas.append(f"{slug} cap {c.get('n','?')}: `paginas` no es «N-M»")
                continue
            desde, hasta = int(m.group(1)), int(m.group(2))
            if desde >= hasta:
                fallas.append(f"{slug} cap {c['n']}: rango de páginas al revés")
            for s in c.get("secciones") or []:
                p = s.get("p")
                # Una sección fuera del rango de su capítulo es casi siempre
                # una página del PDF colada en vez de la impresa.
                if not isinstance(p, int) or not (desde <= p <= hasta):
                    fallas.append(
                        f"{slug} {s.get('num','?')}: p. {p} cae fuera de "
                        f"pp. {desde}-{hasta} del cap. {c['n']}"
                    )
    if fallas:
        print("ERROR  data/stallings.yml no valida:", file=sys.stderr)
        for f in fallas:
            print(f"  · {f}", file=sys.stderr)
        raise SystemExit(1)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quitar", action="store_true",
                    help="saca los bloques de las fichas y borra la página")
    args = ap.parse_args()

    datos = yaml.safe_load(DATOS.read_text(encoding="utf-8"))
    if not args.quitar:
        validar(datos)

    tocadas = 0
    for slug, t in datos["temas"].items():
        if inyectar(slug, plegable(slug, t), args.quitar):
            tocadas += 1
    pagina(datos, args.quitar)

    verbo = "quitados de" if args.quitar else "inyectados en"
    print(f"OK  {len(datos['temas'])} temas {verbo} {tocadas} ficha(s)")


if __name__ == "__main__":
    main()
