#!/usr/bin/env python3
"""Escribe docs/mision.md: el cronograma operativo de los últimos días.

Por qué existe aparte de gen_plan.py
------------------------------------
`plan.yml` reparte TEMAS en bloques. Sirve mientras el único compromiso es el
final. Con tres entregas en cuatro días deja de servir, porque no sabe que el
martes a la mañana no se puede estudiar: un plan que ignora el resto de la
vida se abandona el primer día que no se cumple.

Esta página es hora por hora, con los otros compromisos adentro, y por cada
tema trae **lo mínimo**: la rúbrica que más enunciados del banco cubre, en
forma de checklist que se puede tapar para recitarla.

REGLA NÚMERO UNO
----------------
No se escribe acá ni una línea de contenido conceptual. «Lo mínimo» se LEE de
data/rubricas.yml (que cita las filminas) y los enunciados se leen textuales de
data/banco-finales.yml. Lo único propio de este archivo son los horarios, que
son criterio y están declarados como tal en data/mision.yml.
"""
from __future__ import annotations

import datetime as dt
import json
import pathlib
import re
import sys
from collections import Counter

import yaml

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / "docs" / "mision.md"
AUDIO = RAIZ / "web" / "public" / "audio"
VIDEO = RAIZ / "web" / "public" / "video"

# Espejo de ESCENAS en web/astro.config.mjs. Un tema puede no tener escena.
# `es-tres-tecnicas` alimenta dos fichas, igual que en el sitio.
ESCENAS = {
    "memoria-cache": "cache-correspondencias",
    "interrupciones": "pic-dialogo",
    "entrada-salida": "es-tres-tecnicas",
    "dma": "es-tres-tecnicas",
    "segmentacion": "cauce-nanomips",
    "superescalares": "superescalar-comparacion",
    "paralelismo": "flynn-taxonomia",
    "risc-cisc": "ventana-registros",
    "von-neumann-y-pila": "pila-subrutinas",
}

DIAS_ES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MESES_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
            "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def cargar(nombre: str) -> dict:
    return yaml.safe_load((RAIZ / "data" / nombre).read_text(encoding="utf-8"))


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def linea(txt: str) -> str:
    """Markdown mínimo en una línea: negrita, código y links.

    Igual que en gen_diagramas.py, los textos vienen cortados a 79 columnas y
    una negrita NO puede cruzar un salto de línea, así que primero se juntan
    las líneas y recién después se convierte.
    """
    t = " ".join(str(txt).split())
    partes = re.split(r"(<code>.*?</code>)", t)
    out = []
    for i, p in enumerate(partes):
        if i % 2:
            out.append(p)
            continue
        p = esc(p)
        p = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', p)
        p = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", p)
        p = re.sub(r"`(.+?)`", r"<code>\1</code>", p)
        out.append(p)
    return "".join(out)


def fecha_larga(f: dt.date) -> str:
    return f"{DIAS_ES[f.weekday()]} {f.day} de {MESES_ES[f.month - 1]}"


def estadisticas(banco: dict) -> dict:
    """Incisos esperados por final y en cuántos de los finales aparece.

    Es el ÚNICO criterio de orden y de recorte del plan: sale de los finales
    reales relevados, no de una opinión sobre qué tema es más importante.
    """
    inc, pres = Counter(), Counter()
    n = 0
    for s in banco["simulacros"]:
        if not s.get("completo"):
            continue
        n += 1
        vistos = set()
        for punto in s["puntos"]:
            for i in punto.get("incisos") or []:
                if i.get("tema"):
                    inc[i["tema"]] += 1
                    vistos.add(i["tema"])
        for t in vistos:
            pres[t] += 1
    return {t: {"incisos": inc[t] / n, "presencia": pres[t], "de": n} for t in inc}


def rubrica_principal(rubricas: list, tema: str, preg: str | None = None) -> dict:
    """La rúbrica que hay que poder escribir sí o sí de este tema.

    Si se pasa el id del enunciado estrella, gana la rúbrica que lo cubre:
    la tarjeta muestra los dos juntos y sería incoherente ofrecer el
    checklist de OTRA pregunta debajo del enunciado que más cae. Sin eso,
    la de mayor cobertura, y a igual cobertura la más completa.
    """
    cand = [r for r in rubricas if r["tema"] == tema]
    if not cand:
        raise SystemExit(f"ERROR · el tema '{tema}' no tiene ninguna rúbrica")
    if preg:
        propias = [r for r in cand if preg in (r.get("aplica_a") or [])]
        if propias:
            return max(propias, key=lambda r: len(r["claves"]))
    return max(cand, key=lambda r: (len(r.get("aplica_a") or []), len(r["claves"])))


def pregunta_estrella(banco: dict, tema: str) -> dict | None:
    """El enunciado más repetido del tema: el que más variantes tiene."""
    cand = [p for p in banco["preguntas"] if p.get("tema") == tema]
    if not cand:
        return None
    return max(cand, key=lambda p: len(p.get("variantes") or []))


def minutos_audio(slug: str) -> int | None:
    j = AUDIO / f"{slug}.json"
    if not j.exists():
        return None
    caps = json.loads(j.read_text(encoding="utf-8")).get("capitulos") or []
    return round(max((c.get("t", 0) for c in caps), default=0) / 60) or None


def tiene_video(tema: str) -> str | None:
    e = ESCENAS.get(tema)
    return e if e and (VIDEO / f"{e}.mp4").exists() else None


def num(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def tarjeta_tema(tema: str, banco: dict, rubricas: list, stats: dict,
                 vueltas: int = 1, diagonal: bool = False) -> str:
    """La tarjeta de un tema: cuánto vale, los atajos y «lo mínimo».

    Todo lo que dice sale de otro archivo. Acá sólo se arma el HTML, en UNA
    sola línea: una línea en blanco adentro devuelve el procesador a modo
    markdown y mete un <p> en el medio.
    """
    nombre = banco["temas"][tema]
    st = stats.get(tema, {"incisos": 0, "presencia": 0, "de": 12})
    preg = pregunta_estrella(banco, tema)
    rub = rubrica_principal(rubricas, tema, preg["id"] if preg else None)
    mins = minutos_audio(tema)
    vid = tiene_video(tema)

    peso = (f'{num(st["incisos"])} incisos esperados · aparece en '
            f'{st["presencia"]} de {st["de"]} finales')
    atajos = [f'<a class="mi-a" href="../temas/{tema}/">la ficha</a>']
    if mins:
        atajos.append(f'<a class="mi-a mi-a--au" href="../audio/">audio · '
                      f'{mins} min</a>')
    if vid:
        atajos.append(f'<a class="mi-a mi-a--vi" href="../video/">video</a>')
    atajos.append('<a class="mi-a" href="../practica/camino/">el camino</a>')

    enun = ""
    if preg:
        n = len(preg.get("variantes") or [])
        veces = f" · {n + 1} veces en el banco" if n else ""
        enun = (f'<blockquote class="mi-t__en"><p>«{esc(preg["enunciado"])}»'
                f'<span class="mi-t__id">{preg["id"]}{veces}</span></p>'
                "</blockquote>")

    items = "".join(
        f'<li><label><input type="checkbox" data-k="{rub["id"]}:{i}">'
        f'<span>{linea(c)}</span></label></li>'
        for i, c in enumerate(rub["claves"])
    )
    aviso = ""
    if diagonal:
        aviso = ('<p class="mi-t__dia">En diagonal: el audio a 1,5x y estos '
                 "puntos. No la ficha entera.</p>")
    elif vueltas > 1:
        aviso = (f'<p class="mi-t__dia">{vueltas} vueltas. La segunda es sólo '
                 "«lo mínimo» tapado y escribir.</p>")

    # Las OTRAS rúbricas del tema, plegadas y ordenadas por cuántos
    # enunciados del banco cubre cada una. No se esconden —un tema como
    # interrupciones tiene cinco y la estrella cubre 9 de 21 apariciones—
    # pero cerradas y debajo, que es lo que dice el orden de prioridad.
    otras = sorted(
        (r for r in rubricas if r["tema"] == tema and r["id"] != rub["id"]),
        key=lambda r: -len(r.get("aplica_a") or []),
    )
    extra = ""
    if otras:
        trozos = []
        for o in otras:
            li = "".join(
                f'<li><label><input type="checkbox" data-k="{o["id"]}:{i}">'
                f"<span>{linea(c)}</span></label></li>"
                for i, c in enumerate(o["claves"])
            )
            trozos.append(
                f'<details class="mi-t__min mi-t__min--sec">'
                f"<summary>{linea(o['titulo'])}"
                f'<span class="mi-t__c">{len(o["claves"])}</span></summary>'
                '<button type="button" class="mi-t__tap">Tapar y recitar</button>'
                f'<ul class="mi-t__ul mi-t__ul--sec">{li}</ul>'
                f'<p class="fuentes">Fuente: {linea(o["fuente"])}</p></details>'
            )
        extra = (f'<p class="mi-t__otras">Después de eso, si llegás '
                 f'({len(otras)} más):</p>' + "".join(trozos))

    return (
        f'<div class="mi-t" data-tema="{tema}">'
        f'<div class="mi-t__cab"><span class="mi-t__n">{esc(nombre)}</span>'
        f'<span class="mi-t__peso">{peso}</span></div>'
        f'<div class="mi-t__at">{"".join(atajos)}</div>'
        f"{enun}{aviso}"
        f'<details class="mi-t__min" open><summary>Lo mínimo que tenés que '
        f'poder escribir <span class="mi-t__c">{len(rub["claves"])}</span>'
        "</summary>"
        f'<p class="mi-t__sub">{linea(rub["titulo"])}</p>'
        '<button type="button" class="mi-t__tap">Tapar y recitar</button>'
        f'<ul class="mi-t__ul">{items}</ul>'
        f'<p class="fuentes">Fuente: {linea(rub["fuente"])}</p>'
        f'<p class="mi-t__ext">{linea(rub.get("extension", ""))}</p>'
        "</details>"
        f"{extra}</div>"
    )


ETIQUETA = {
    "tema": "Tema", "corte": "Corte", "cierre": "Cierre",
    "simulacro": "Simulacro", "correccion": "Corrección",
    "repaso_audio": "Repaso en audio", "repaso_errores": "Repaso por errores",
    "repaso_final": "Repaso final", "tema_suelto": "El que quedó flojo",
    "examen": "EXAMEN", "otro": "Otra materia",
}


def bloque_html(b: dict, k: str, banco: dict, rubricas: list, stats: dict,
                comp: dict) -> str:
    tipo = b.get("tipo", "tema")
    hora = b.get("desde", "")
    if b.get("hasta"):
        hora += f" – {b['hasta']}"
    clases = f"mi-b mi-b--{tipo}"
    if tipo == "otro" and b.get("compromiso"):
        clases += f" mi-b--c-{b['compromiso']}"

    if tipo == "tema":
        tit = banco["temas"][b["tema"]]
    elif tipo in ("otro", "examen"):
        tit = comp[b["compromiso"]]["que"]
    else:
        tit = ETIQUETA.get(tipo, tipo)

    marca = ""
    if tipo not in ("corte", "examen"):
        marca = (f'<input type="checkbox" class="mi-b__ch" data-k="{k}" '
                 f'aria-label="Hecho">')
    nota = f'<p class="mi-b__nota">{linea(b["nota"])}</p>' if b.get("nota") else ""
    cuerpo = ""
    if tipo == "tema":
        cuerpo = tarjeta_tema(b["tema"], banco, rubricas, stats,
                              b.get("vueltas", 1), b.get("diagonal", False))
    return (
        f'<div class="{clases}">'
        f'<div class="mi-b__cab">{marca}<span class="mi-b__h">{esc(hora)}</span>'
        f'<span class="mi-b__t">{esc(tit)}</span>'
        f'<span class="mi-b__e">{ETIQUETA.get(tipo, tipo)}</span></div>'
        f"{nota}{cuerpo}</div>"
    )


def cabecera(comp: dict, hoy: dt.date) -> str:
    tarj = []
    for c in comp.values():
        cuando = dt.datetime.fromisoformat(c["cuando"])
        faltan = (cuando.date() - hoy).days
        cd = ("hoy" if faltan == 0 else
              "mañana" if faltan == 1 else f"en {faltan} días")
        hora = cuando.strftime("%H:%M")
        tarj.append(
            f'<div class="mi-c" style="--h:{c["color"]}">'
            f'<span class="mi-c__cd">{cd}</span>'
            f'<span class="mi-c__q">{esc(c["que"])}</span>'
            f'<span class="mi-c__w">{fecha_larga(cuando.date())}'
            f'{"" if hora == "00:00" else " · " + hora}'
            f'{" · " + esc(c["donde"]) if c.get("donde", "—") != "—" else ""}</span>'
            f'<span class="mi-c__n">{linea(c.get("nota", ""))}</span></div>'
        )
    return f'<div class="mi-cs">{"".join(tarj)}</div>'


def cadena_html(cadena: list, banco: dict) -> str:
    filas = []
    for e in cadena:
        filas.append(
            f'<li class="mi-k">'
            f'<span class="mi-k__p"><a href="../temas/{e["de"]}/">'
            f'{esc(banco["temas"][e["de"]])}</a>'
            f'<span class="mi-k__fl">→</span>'
            f'<a href="../temas/{e["a"]}/">{esc(banco["temas"][e["a"]])}</a>'
            "</span>"
            f'<span class="mi-k__q">{linea(e["que"])}</span>'
            f'<span class="fuentes">{linea(e["cita"])}</span></li>'
        )
    return f'<ul class="mi-ks">{"".join(filas)}</ul>'


def main() -> int:
    mis = cargar("mision.yml")
    banco = cargar("banco-finales.yml")
    rubricas = cargar("rubricas.yml")["rubricas"]
    meta = mis["meta"]
    comp = {c["id"]: c for c in meta["compromisos"]}
    stats = estadisticas(banco)
    hoy = dt.date.today()

    # --- validación: igual que los otros generadores, aborta, no avisa -----
    errs = []
    vistos = set()
    for d in mis["dias"]:
        for b in d["bloques"]:
            t = b.get("tipo", "tema")
            if t == "tema":
                if b.get("tema") not in banco["temas"]:
                    errs.append(f"tema inexistente: {b.get('tema')!r}")
                else:
                    vistos.add(b["tema"])
                    rubrica_principal(rubricas, b["tema"])
            if t in ("otro", "examen") and b.get("compromiso") not in comp:
                errs.append(f"compromiso inexistente: {b.get('compromiso')!r}")
    for e in mis["cadena"]:
        for lado in ("de", "a"):
            if e[lado] not in banco["temas"]:
                errs.append(f"cadena: tema inexistente {e[lado]!r}")
    ultimo = max(dt.datetime.fromisoformat(c["cuando"]).date()
                 for c in comp.values())
    if ultimo < hoy:
        errs.append(f"el último compromiso fue el {ultimo}: la misión ya pasó")
    if errs:
        print("ERROR · data/mision.yml no valida:", file=sys.stderr)
        for e in errs:
            print(f"  · {e}", file=sys.stderr)
        return 1
    faltan = sorted(set(banco["temas"]) - vistos)

    # --- la página --------------------------------------------------------
    p = [
        "# La misión",
        "",
        "Una sola página con **todo lo que queda**: los tres compromisos en el",
        "mismo calendario, qué hacer en cada bloque, y por cada tema **lo",
        "mínimo que tenés que poder escribir**. Se tilda a medida que avanzás",
        "y se guarda en este dispositivo.",
        "",
        cabecera(comp, hoy),
        "",
        '<div class="mi-pr" data-mi-progreso><div class="mi-pr__b">'
        '<span class="mi-pr__f"></span></div>'
        '<p class="mi-pr__t">Marcá algo para empezar.</p></div>',
        "",
        "!!! danger \"El orden no es una opinión\"",
        "    Los temas van ordenados por **cuántos incisos de cada uno trae un",
        "    final de verdad**, contado sobre los 12 finales completos del",
        "    banco. Por eso caché va primero (aparece en los 12, sin una sola",
        "    excepción) y von Neumann y RISC van en diagonal el lunes (suman",
        "    el 8 % de un final entre los dos, con 15.000 palabras de ficha).",
        "",
        "    Si un día se cae, **lo que se recorta es de abajo**, nunca de",
        "    arriba. [Ver la tabla completa](../finales/frecuencia/).",
        "",
    ]
    if faltan:
        p += [f"<!-- TODO: temas sin bloque en la misión: {', '.join(faltan)} -->", ""]

    for d in mis["dias"]:
        f = dt.date.fromisoformat(d["fecha"])
        estado = ("hoy" if f == hoy else "pasado" if f < hoy else "futuro")
        badge = {"hoy": "HOY", "pasado": "ya pasó", "futuro": ""}[estado]
        p += [
            f'<section class="mi-d mi-d--{estado}">',
            f'<h2 class="mi-d__h">{fecha_larga(f).capitalize()}'
            f'{f" <span class=\"mi-d__b\">{badge}</span>" if badge else ""}</h2>',
            f'<p class="mi-d__t">{esc(d["titulo"])}</p>',
            f'<p class="mi-d__a">{linea(d["animo"])}</p>',
        ]
        for i, b in enumerate(d["bloques"]):
            p.append(bloque_html(b, f'{d["fecha"]}#{i}', banco, rubricas,
                                 stats, comp))
        p += ["</section>", ""]

    p += [
        "## Cómo se conecta todo",
        "",
        "Un final de 5 puntos rara vez pregunta un tema aislado. Si sabés por",
        "dónde se tocan, **un punto que no estudiaste se puede atacar desde el",
        "que sí**. Cada eslabón lleva la filmina en la que la cátedra lo dice.",
        "",
        cadena_html(mis["cadena"], banco),
        "",
        "## La rutina de cada tema",
        "",
        "Está pensada para que el peso **no** caiga en leer en silencio:",
        "escuchás y seguís con los ojos, que es muy distinto.",
        "",
    ]
    total = sum(x["minutos"] for x in meta["rutina"])
    pasos = "".join(
        f'<li class="mi-r"><span class="mi-r__m">{x["minutos"]}′</span>'
        f'<span class="mi-r__p">{linea(x["paso"])}</span>'
        f'<span class="mi-r__d">{linea(x["detalle"])}</span></li>'
        for x in meta["rutina"]
    )
    p += [f'<ol class="mi-rs">{pasos}</ol>', "",
          f"Total: **{total} minutos** por tema.", ""]

    OUT.write_text("\n".join(p) + "\n", encoding="utf-8")
    nt = sum(1 for d in mis["dias"] for b in d["bloques"]
             if b.get("tipo") == "tema")
    claves = 0
    for t_ in vistos:
        pe = pregunta_estrella(banco, t_)
        claves += len(rubrica_principal(rubricas, t_,
                                        pe["id"] if pe else None)["claves"])
    print(f"OK  {len(mis['dias'])} días · "
          f"{sum(len(d['bloques']) for d in mis['dias'])} bloques · "
          f"{nt} bloques de tema · {len(vistos)}/{len(banco['temas'])} temas · "
          f"{claves} puntos de «lo mínimo» · {len(mis['cadena'])} eslabones")
    if faltan:
        print(f"    ATENCIÓN: sin bloque propio: {', '.join(faltan)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
