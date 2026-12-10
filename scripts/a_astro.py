#!/usr/bin/env python3
"""Convierte el markdown de MkDocs Material a markdown de Starlight.

Lee `docs/` y escribe `web/src/content/docs/`. Es un paso de BUILD, no una
migración de una sola vez: `docs/` sigue siendo la fuente de verdad, la editan
los generadores de siempre, y esto traduce la sintaxis.

Mantenerlo así tiene una razón concreta: mientras los dos sitios convivan, un
arreglo de contenido se hace UNA vez y sale en los dos. Si en algún momento
MkDocs se apaga, se corre esto por última vez y se borra.

-------------------------------------------------------------------------------
POR QUÉ TODO SALE EN .md Y NO EN .mdx
-------------------------------------------------------------------------------
Los 57 widgets llevan sus datos embebidos en
`<script type="application/json">{…}</script>`. En .mdx, MDX lee esa `{` como
una expresión JSX y el build muere con "Could not parse expression with acorn".
Está probado y reproducido: ver web/MIGRACION.md.

La consecuencia es que NO se pueden usar los componentes de Starlight, que sólo
existen en .mdx. Por eso las pestañas y las grillas de tarjetas se emiten como
HTML con clases propias, que `pestanas.js` y el CSS levantan. Es el mismo
criterio que ya usaba el sitio: JS plano, sin build, sin framework.

Uso:  python3 scripts/a_astro.py
"""
from __future__ import annotations

import pathlib
import re
import shutil
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / "docs"
DESTINO = RAIZ / "web" / "src" / "content" / "docs"
PUBLICO = RAIZ / "web" / "public"

# MkDocs tiene 12 tipos de admonición; Starlight tiene 4. El mapeo conserva el
# TÍTULO original, así que no se pierde el matiz: un `!!! danger "Regla número
# uno"` sigue diciendo "Regla número uno" aunque el color sea el de danger.
ASIDE = {
    "note": "note", "info": "note", "important": "note", "quote": "note",
    "question": "note", "abstract": "note", "example": "note",
    "tip": "tip", "success": "tip",
    "warning": "caution", "caution": "caution",
    "danger": "danger", "error": "danger", "bug": "danger", "failure": "danger",
}

# Los iconos son decorativos salvo los dos de la tabla del banco, que marcan si
# una pregunta tiene respuesta o no. Ésos sí significan algo y se conservan.
ICONOS = {
    "check-circle": "✓",
    "close-circle": "✗",
    "circle-half-full": "◐",
}

RE_ADMON = re.compile(r'^(!!!|\?\?\?\+?)\s+(\w+)(?:\s+"([^"]*)")?\s*$')
RE_PEST = re.compile(r'^===\s+"([^"]*)"\s*$')
RE_ICONO = re.compile(r":material-([a-z0-9-]+):")
RE_GRID = re.compile(r'^<div class="grid cards" markdown>\s*$')


def base_del_config() -> str:
    """El `base` sale de astro.config.mjs para no tener dos fuentes de verdad.

    Hace falta acá porque los diagramas viven en /public y Astro NO reescribe
    rutas absolutas en markdown: si el .md dice `/diagramas/x.svg`, en
    producción se busca en la raíz del dominio y da 404. La ruta tiene que
    salir escrita con el base adelante, y el único que lo sabe es el config.
    """
    cfg = (RAIZ / "web" / "astro.config.mjs").read_text(encoding="utf-8")
    m = re.search(r"^const base = '([^']*)'", cfg, re.M)
    if not m:
        raise SystemExit("ERROR: no encontré `const base` en web/astro.config.mjs")
    return m.group(1).rstrip("/")


BASE = base_del_config()


def desindentar(lineas: list[str]) -> list[str]:
    """Saca 4 espacios de indentación a un bloque de admonición o pestaña."""
    return [l[4:] if l.startswith("    ") else l for l in lineas]


def tomar_bloque(lineas: list[str], i: int) -> tuple[list[str], int]:
    """Las líneas indentadas (o vacías) que siguen a la posición i."""
    cuerpo: list[str] = []
    while i < len(lineas):
        l = lineas[i]
        if l.strip() == "":
            cuerpo.append("")
            i += 1
            continue
        if l.startswith("    "):
            cuerpo.append(l)
            i += 1
            continue
        break
    while cuerpo and cuerpo[-1] == "":
        cuerpo.pop()
    return cuerpo, i


def iconos(texto: str) -> str:
    def rep(m: re.Match) -> str:
        nombre = m.group(1)
        if nombre in ICONOS:
            return ICONOS[nombre]
        return ""  # decorativo: se cae y queda el texto del enlace
    return RE_ICONO.sub(rep, texto)


def enlaces(texto: str, es_index: bool) -> str:
    """Reescribe los links .md de MkDocs a las URLs con barra de Starlight.

    MkDocs con `use_directory_urls` sirve `docs/temas/buses.md` en
    `/temas/buses/`, y reescribe solo los `](buses.md)`. Astro no reescribe
    nada, así que hay que dejar la URL final escrita.

    La regla depende de cómo se sirve LA PÁGINA QUE CONTIENE el link:

    · Una página normal, `docs/temas/buses.md`, se sirve en `/temas/buses/`,
      o sea un nivel MÁS ABAJO de donde está el archivo. Un link a un hermano
      necesita subir uno: `](dma.md)` → `../dma/`.

    · Un `index.md`, `docs/finales/index.md`, se sirve en `/finales/`, que es
      exactamente donde está el archivo. El mismo link NO lleva `../`:
      `](frecuencia.md)` → `frecuencia/`.

    Confundir los dos casos fue lo que rompió 34 links en la primera corrida.
    """
    arriba = "" if es_index else "../"
    def rep(m: re.Match) -> str:
        txt, destino = m.group(1), m.group(2)
        if destino.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        ancla = ""
        if "#" in destino:
            destino, ancla = destino.split("#", 1)
            ancla = "#" + ancla
        if destino.endswith(".svg"):
            # Los diagramas se sirven desde /public, no son assets de build.
            return f"[{txt}]({BASE}/diagramas/{destino.rsplit('/', 1)[-1]})"
        if not destino.endswith(".md"):
            return m.group(0)
        destino = destino[:-3]
        if destino.endswith("index"):
            destino = destino[: -len("index")]
        else:
            destino += "/"
        return f"[{txt}]({arriba}{destino}{ancla})" if (arriba or destino) else f"[{txt}](./{ancla})"

    # El `!` de las imágenes queda fuera del match y se conserva solo.
    return re.sub(r"\[([^\]]*)\]\(([^)]+)\)", rep, texto)


def convertir(texto: str, es_index: bool) -> str:
    lineas = texto.split("\n")
    salida: list[str] = []
    titulo = None
    i = 0

    while i < len(lineas):
        l = lineas[i]

        # --- Título: Starlight lo pone desde el frontmatter --------------
        if titulo is None and l.startswith("# "):
            titulo = l[2:].strip()
            i += 1
            continue

        # --- Admoniciones ------------------------------------------------
        m = RE_ADMON.match(l)
        if m:
            marca, tipo, tit = m.group(1), m.group(2).lower(), m.group(3)
            cuerpo, i = tomar_bloque(lineas, i + 1)
            cuerpo = desindentar(cuerpo)
            interior = convertir_cuerpo(cuerpo, es_index)
            if marca.startswith("???"):
                # Plegable: Starlight no tiene aside plegable, va <details>.
                abierto = " open" if marca == "???+" else ""
                salida += [f"<details{abierto}>",
                           f"<summary>{iconos(tit or tipo)}</summary>",
                           ""] + interior + ["", "</details>", ""]
            else:
                clase = ASIDE.get(tipo, "note")
                enc = f":::{clase}" + (f"[{iconos(tit)}]" if tit else "")
                salida += [enc] + interior + [":::", ""]
            continue

        # --- Pestañas ----------------------------------------------------
        m = RE_PEST.match(l)
        if m:
            paneles: list[tuple[str, list[str]]] = []
            while i < len(lineas):
                mm = RE_PEST.match(lineas[i])
                if not mm:
                    break
                etiqueta = mm.group(1)
                cuerpo, i = tomar_bloque(lineas, i + 1)
                paneles.append((etiqueta, convertir_cuerpo(desindentar(cuerpo), es_index)))
                while i < len(lineas) and lineas[i].strip() == "":
                    i += 1
            salida.append('<div class="pest">')
            for n, (etiqueta, cuerpo) in enumerate(paneles):
                sel = ' data-sel="1"' if n == 0 else ""
                salida += [f'<div class="pest__panel" data-et="{etiqueta}"{sel}>', ""]
                salida += cuerpo
                salida += ["", "</div>"]
            salida += ["</div>", ""]
            continue

        # --- Grilla de tarjetas ------------------------------------------
        if RE_GRID.match(l):
            salida.append('<div class="tarjetas">')
            i += 1
            continue

        salida.append(enlaces(iconos(l), es_index))
        i += 1

    cuerpo = "\n".join(salida).strip("\n")
    # Starlight pide title en el frontmatter y lo renderiza él.
    t = (titulo or "Sin título").replace('"', "'")
    return f'---\ntitle: "{t}"\n---\n\n{cuerpo}\n'


def convertir_cuerpo(lineas: list[str], es_index: bool) -> list[str]:
    """Convierte el interior de una admonición o pestaña (puede anidar)."""
    texto = convertir("\n".join(lineas), es_index)
    # convertir() agrega frontmatter; acá no va.
    return texto.split("---\n", 2)[-1].strip("\n").split("\n")


def main() -> int:
    if not ORIGEN.exists():
        print("ERROR: no existe docs/", file=sys.stderr)
        return 1

    if DESTINO.exists():
        shutil.rmtree(DESTINO)
    DESTINO.mkdir(parents=True)

    n = 0
    for md in sorted(ORIGEN.rglob("*.md")):
        rel = md.relative_to(ORIGEN)
        destino = DESTINO / rel
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(
            convertir(md.read_text(encoding="utf-8"), md.stem == "index"),
            encoding="utf-8",
        )
        n += 1

    # --- Sidebar, derivado del nav de mkdocs.yml -----------------------
    # Se genera en vez de escribirse a mano para que no se desincronice:
    # agregar una página al nav de MkDocs la pone también en Starlight.
    import json
    import yaml

    # mkdocs.yml trae tags de Python (`!!python/name:` para los iconos de
    # Material) que safe_load rechaza. Acá sólo interesa el `nav`, así que se
    # ignora cualquier tag desconocido en vez de pedir el loader inseguro.
    class LectorMkDocs(yaml.SafeLoader):
        pass

    LectorMkDocs.add_multi_constructor(
        "", lambda loader, sufijo, nodo: None
    )

    mk = yaml.load((RAIZ / "mkdocs.yml").read_text(encoding="utf-8"),
                   Loader=LectorMkDocs)

    def url(ruta: str) -> str:
        r = ruta[:-3] if ruta.endswith(".md") else ruta
        if r.endswith("index"):
            r = r[: -len("index")]
        return "/" + r.strip("/") + ("/" if r.strip("/") else "")

    def entrada(nodo):
        if isinstance(nodo, str):                      # "temas/index.md"
            return {"label": "Todos", "link": url(nodo)}
        (etiqueta, valor), = nodo.items()
        if isinstance(valor, str):                     # "Buses: temas/buses.md"
            return {"label": etiqueta, "link": url(valor)}
        return {"label": etiqueta,                     # grupo
                "items": [entrada(x) for x in valor]}

    barra = [entrada(x) for x in mk.get("nav") or []]
    (RAIZ / "web" / "src" / "sidebar.json").write_text(
        json.dumps(barra, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Los SVG de los diagramas y lo de assets/ van a /public.
    diag = ORIGEN / "diagramas"
    if diag.exists():
        dst = PUBLICO / "diagramas"
        dst.mkdir(parents=True, exist_ok=True)
        for svg in diag.glob("*.svg"):
            shutil.copy2(svg, dst / svg.name)

    shutil.copy2(ORIGEN / "assets" / "javascripts" / "practica.js",
                 PUBLICO / "practica.js")
    shutil.copy2(ORIGEN / "assets" / "stylesheets" / "practica.css",
                 RAIZ / "web" / "src" / "styles" / "practica.css")

    print(f"OK  {n} páginas convertidas · {len(barra)} entradas de sidebar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
