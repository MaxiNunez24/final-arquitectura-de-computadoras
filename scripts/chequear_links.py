#!/usr/bin/env python3
"""Busca links internos rotos en el sitio ya construido (web/dist/).

Astro no avisa de un link roto: construye igual y el 404 se descubre en
producción. Ya pasó dos veces —el `quiz/` de Contrarreloj y la entrada del
Audiolibro antes de generarla—, así que esto corre a mano antes de publicar.

Uso:
    cd web && npm run build
    python3 scripts/chequear_links.py

Sale con 1 si hay algo roto, para poder encadenarlo en CI.

!!! Ojo con el chequeo
    Un DIRECTORIO que existe NO alcanza para que la URL funcione: tiene que
    haber un archivo, o un `index.html` adentro. La primera versión de este
    script daba por bueno `/audio/` porque `dist/audio/` existía con los MP3,
    y la página de la que colgaba el link ni siquiera estaba generada.
"""

from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

for _f in (sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

RAIZ = Path(__file__).resolve().parent.parent
DIST = RAIZ / "web" / "dist"

REF = re.compile(r'(?:href|src)="([^"]+)"')


def base_del_config() -> str:
    cfg = (RAIZ / "web" / "astro.config.mjs").read_text(encoding="utf-8")
    m = re.search(r"^const base = '([^']*)'", cfg, re.M)
    if not m:
        raise SystemExit("ERROR: no encontré `const base` en web/astro.config.mjs")
    return m.group(1).rstrip("/")


def main() -> int:
    if not DIST.exists():
        print("ERROR  no hay web/dist/: corré `cd web && npm run build` primero",
              file=sys.stderr)
        return 1

    base = base_del_config()
    rotos: set[tuple[str, str]] = set()
    total = 0
    paginas = 0

    for f in DIST.rglob("*.html"):
        paginas += 1
        html = f.read_text(encoding="utf-8", errors="replace")
        for href in REF.findall(html):
            if not href.startswith(base):
                continue
            total += 1
            ruta = urllib.parse.unquote(href.split("#")[0].split("?")[0])
            p = DIST / ruta[len(base):].lstrip("/")
            if not (p.is_file() or (p / "index.html").is_file()):
                rotos.add((href, f.relative_to(DIST).as_posix()))

    print(f"{paginas} páginas · {total} referencias internas · {len(rotos)} rotas")
    for href, desde in sorted(rotos):
        print(f"  ROTO  {href}   (desde {desde})")
    return 1 if rotos else 0


if __name__ == "__main__":
    sys.exit(main())
