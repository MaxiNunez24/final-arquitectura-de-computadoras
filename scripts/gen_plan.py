#!/usr/bin/env python3
"""Genera docs/plan.md a partir de data/plan.yml.

Las fechas del plan son RELATIVAS: cada bloque declara `desde`/`hasta` en días
antes del final, y acá se resuelven contra `meta.final`. Reprogramar el plan
entero es cambiar una sola línea del YAML.

El PESO de cada bloque —qué porcentaje del banco de finales cubre— se calcula
desde data/banco-finales.yml, para que la tabla no mienta si mañana se agregan
preguntas.

Uso:  python3 scripts/gen_plan.py
"""
from __future__ import annotations

import datetime as dt
import json
import pathlib
import sys
from collections import Counter

import yaml

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
OUT = RAIZ / "docs" / "plan.md"

AVISO = (
    "<!-- Generado por scripts/gen_plan.py desde data/plan.yml.\n"
    "     No editar a mano: los cambios se pierden en la próxima corrida. -->\n"
)

DIAS_ES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MESES_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
            "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def cargar(nombre: str) -> dict:
    return yaml.safe_load((DATA / nombre).read_text(encoding="utf-8"))


def apariciones_por_tema(banco: dict) -> Counter:
    """Mismo conteo que usa scripts/gen_banco.py para la tabla de frecuencia."""
    frec: Counter = Counter()
    for p in banco["preguntas"]:
        total = max(1, len(p.get("fechas") or []))
        for v in p.get("variantes") or []:
            total += max(1, len(v.get("fechas") or []))
        frec[p["tema"]] += total
        for t in p.get("tambien_en") or []:
            frec[t] += 1
    return frec


def fecha_larga(f: dt.date) -> str:
    return f"{DIAS_ES[f.weekday()]} {f.day} de {MESES_ES[f.month - 1]}"


def corto(f: dt.date) -> str:
    return f"{f.day}/{f.month}"


def rango(ini: dt.date, fin: dt.date, union: str = " al ") -> str:
    """Un bloque de un solo día se escribe una sola vez, no «12/12 al 12/12».

    Hace falta desde que los bloques dejaron de ser semanas: con el plan de 6
    días hay dos que duran un día.
    """
    return corto(ini) if ini == fin else corto(ini) + union + corto(fin)


def main() -> int:
    plan = cargar("plan.yml")
    banco = cargar("banco-finales.yml")
    temas: dict[str, str] = banco["temas"]
    frec = apariciones_por_tema(banco)
    total_apariciones = sum(frec.values())

    meta = plan["meta"]
    final = dt.date.fromisoformat(meta["final"])
    hoy = dt.date.today()

    # --- Validación -------------------------------------------------------
    fallos: list[str] = []
    if final <= hoy:
        fallos.append(
            f"meta.final es {final} y hoy es {hoy}: el plan ya venció. "
            "Actualizá la fecha de la mesa en data/plan.yml."
        )

    # El plan no puede arrancar en el pasado. CLAUDE.md venía afirmando que
    # este chequeo existía y en realidad no estaba: sólo se validaba que la
    # fecha del final no hubiera pasado. Es justo el error que deja un bloque
    # entero vencido el día que se acorta el calendario.
    arranque = max(b["desde"] for b in plan["bloques"])
    dias = (final - hoy).days
    if arranque > dias:
        fallos.append(
            f"el plan arranca {arranque} días antes del final, pero hoy "
            f"faltan {dias}: el primer bloque ya nacería vencido. Achicá los "
            f"'desde'/'hasta' de data/plan.yml para que entren en {dias} días."
        )

    vistos: set[str] = set()
    for b in plan["bloques"]:
        if b["desde"] < b["hasta"]:
            fallos.append(f"{b['id']}: 'desde' ({b['desde']}) debe ser mayor que 'hasta' ({b['hasta']})")
        for slug in b.get("temas") or []:
            if slug not in temas:
                fallos.append(f"{b['id']}: tema desconocido {slug!r}")
            if slug in vistos:
                fallos.append(f"{b['id']}: el tema {slug!r} ya estaba en un bloque anterior")
            vistos.add(slug)

    faltan = sorted(set(temas) - vistos)
    if faltan:
        fallos.append("temas que el plan no cubre: " + ", ".join(faltan))

    if fallos:
        print("ERROR — data/plan.yml no valida:", file=sys.stderr)
        for f in fallos:
            print("  · " + f, file=sys.stderr)
        return 1

    # --- Armado de los bloques --------------------------------------------
    bloques = []
    filas = []

    for b in plan["bloques"]:
        ini = final - dt.timedelta(days=b["desde"])
        fin = final - dt.timedelta(days=b["hasta"])
        peso = sum(frec[s] for s in (b.get("temas") or []))
        pct = 100 * peso / total_apariciones if total_apariciones else 0

        tareas = []
        for slug in b.get("temas") or []:
            tareas.append({
                "titulo": temas[slug],
                "detalle": "La rutina completa: banco → ficha con checkpoints → "
                           "chips → respuesta a mano → rúbrica → quiz.",
                "enlace": f"../temas/{slug}/",
            })
        # Las `extra` van después de los temas, salvo las marcadas con
        # `primero: true`. Hizo falta para la inscripción al final: es una
        # tarea con fecha de cierre, y ofrecerla al final de la lista de un
        # bloque de cuatro temas es ofrecerla cuando ya venció.
        for e in b.get("extra") or []:
            tarea = {
                "titulo": e["titulo"],
                "detalle": " ".join(e["detalle"].split()),
                "enlace": f"../{e['enlace']}" if e.get("enlace") else "",
            }
            if e.get("primero"):
                tareas.insert(0, tarea)
            else:
                tareas.append(tarea)

        bloques.append({
            "id": b["id"],
            "rango": rango(ini, fin),
            "titulo": b["titulo"],
            "porque": " ".join(b["porque"].split()),
            "tareas": tareas,
            "metas": b.get("metas") or [],
            "aviso": " ".join((b.get("aviso") or "").split()),
            "vencido": fin < hoy,
            "actual": ini <= hoy <= fin,
        })

        nombres = ", ".join(temas[s] for s in (b.get("temas") or [])) or "—"
        filas.append(
            f"| **{rango(ini, fin, ' – ')}** | {b['titulo'].split('—')[0].strip()} "
            f"| {nombres} | {pct:.0f} % |"
        )

    faltan_dias = (final - hoy).days

    # --- Página -----------------------------------------------------------
    crudo = json.dumps({"bloques": bloques}, ensure_ascii=False,
                       separators=(",", ":")).replace("<", "\\u003c")

    aviso_fecha = ""
    if not meta.get("fecha_confirmada", False):
        aviso_fecha = (
            '!!! danger "Confirmá la fecha de la mesa"\n'
            f"    El plan está armado sobre el **{fecha_larga(final)}**, que es una "
            "fecha **provisoria**. En cuanto tengas la definitiva, cambiá "
            "`meta.final` en `data/plan.yml` y corré `python3 scripts/gen_plan.py`: "
            "todo el calendario se recalcula solo.\n\n"
        )

    cuerpo = [
        AVISO,
        "# Plan de estudio\n",
        f"**Faltan {faltan_dias} días.** El final es el "
        f"**{fecha_larga(final)} a las {meta['hora']}, aula {meta['aula']}**.\n",
        aviso_fecha,
        # Desde el 12/12/2026 esta página NO es la que se sigue día a día.
        # La misión conoce los otros dos compromisos de esa semana (la
        # exposición de Proyecto de Software y el parcial de Redes); este
        # plan sólo conoce el final, así que reparte horas que no existen.
        # Se deja porque el reparto por bloques y el peso en el banco siguen
        # siendo correctos y son lo que la misión usa para ordenar.
        '!!! danger "Seguí la misión, no esta página"\n'
        "    Esta página reparte los días **como si el final fuera lo único "
        "que tenés esa semana**, y no lo es. [**La misión**](../mision/) es "
        "el mismo plan pero hora por hora y con el resto de los compromisos "
        "adentro: es la que hay que abrir cada mañana.\n\n"
        "    Lo que sí sirve de acá es el **reparto por bloques** y el "
        "**peso en el banco** de cada tema, que es de donde la misión saca "
        "el orden.\n",
        '!!! tip "Cómo usar esta página"\n'
        "    Tildá las tareas a medida que las hacés: **se guardan en este "
        "dispositivo**. El bloque en curso aparece resaltado y los que ya "
        f"pasaron se atenúan. Dedicación: **{meta['horas_por_dia']} por día** "
        f"entre semana, **{meta['horas_finde']} el fin de semana**.\n",
        "## De un vistazo\n",
        "| Cuándo | Foco | Temas | Peso en el banco |",
        "|---|---|---|---:|",
        *filas,
        "",
        '!!! warning "De dónde sale este reparto"\n'
        "    El **orden de los temas no es criterio propio**: sale de la "
        "[tabla de frecuencia](finales/frecuencia.md), que cuenta apariciones "
        "reales en los finales relevados. Lo que más se tomó va primero, con "
        "más días por delante para que decante.\n\n"
        "    **Las horas sí son una estimación**, hecha sobre el tamaño de cada "
        "ficha más el tiempo de escribir a mano y corregir.\n",
        "## La rutina de cada tema\n",
        "Se repite **en todos los temas**, y el orden importa: las preguntas van "
        "**antes** que la ficha, y la teoría al final y sólo como parche.\n",
        "| | Paso | Tiempo |",
        "|---:|---|---:|",
    ]

    for i, p in enumerate(plan["rutina"], 1):
        detalle = " ".join(p["detalle"].split())
        cuerpo.append(
            f"| **{i}** | **{p['paso']}**<br><small>{detalle}</small> "
            f"| {p['minutos']} min |"
        )

    suma = sum(p["minutos"] for p in plan["rutina"])
    h, m = divmod(suma, 60)
    cuerpo.append(f"\n**Total por tema: {h} h {m:02d}.**\n")

    cuerpo.append("## Todos los días\n")
    for d in plan.get("diario") or []:
        # El `enlace` del YAML se venía ignorando y las tareas diarias salían
        # sin link, que es justo lo que hace falta para empezarlas. El `../`
        # es el mismo prefijo que usan las tareas de los bloques: la página se
        # sirve en /plan/, así que sin él el link cuelga de ahí.
        titulo = (f"[{d['titulo']}](../{d['enlace']})" if d.get("enlace")
                  else d["titulo"])
        cuerpo.append(
            f"- **{titulo}** ({d['minutos']} min) — "
            f"{' '.join(d['detalle'].split())}"
        )
    cuerpo.append("")

    cuerpo.append("## Día por día\n")
    cuerpo.append(
        f'<div class="pract" data-tipo="plan" data-datos="d-plan"></div>\n'
        f'<script type="application/json" id="d-plan">{crudo}</script>\n'
    )

    cuerpo.append("\n## Qué NO hacer\n")
    for x in plan.get("no_hacer") or []:
        cuerpo.append(f"- {x}")

    cuerpo.append(
        '\n<p class="fuentes">Fuente del reparto: <code>data/banco-finales.yml</code> '
        "(frecuencia real de los finales). El plan y los tiempos: "
        "<code>data/plan.yml</code>.</p>\n"
    )

    OUT.write_text("\n".join(cuerpo), encoding="utf-8")

    # --- La portada, desde la MISMA fecha --------------------------------
    # La fecha estaba escrita a mano en docs/index.md y quedó desfasada: el
    # sitio siguió anunciando una mesa que ya había pasado. Ahora vive sólo en
    # data/plan.yml y se inyecta acá, entre marcas.
    portada = RAIZ / "docs" / "index.md"
    txt = portada.read_text(encoding="utf-8")
    ini, fin = "<!-- plan:fecha -->", "<!-- /plan:fecha -->"
    if ini in txt and fin in txt:
        if meta.get("fecha_confirmada", False):
            bloque = (
                f'!!! danger "Mesa: {fecha_larga(final)}, {meta["hora"]}, '
                f'aula {meta["aula"]}"\n'
                f"    Faltan **{faltan_dias} días**. "
                f"[Ver el plan de estudio](plan.md).\n"
            )
        else:
            # El mes salía hardcodeado como "septiembre" y sobrevivió a dos
            # cambios de mesa. Sale de la fecha.
            mes = MESES_ES[final.month - 1]
            bloque = (
                f'!!! warning "Mesa de {mes} — fecha sin confirmar"\n'
                f"    El sitio trabaja con el **{fecha_larga(final)}** como "
                f"fecha provisoria (faltarían {faltan_dias} días). "
                "En cuanto se sepa la definitiva se actualiza y el plan entero "
                "se recalcula. [Ver el plan de estudio](plan.md).\n"
            )
        nuevo = f"{ini}\n{bloque}{fin}"
        antes = txt
        i, f = txt.index(ini), txt.index(fin) + len(fin)
        txt = txt[:i] + nuevo + txt[f:]
        if txt != antes:
            portada.write_text(txt, encoding="utf-8")
    else:
        print("    AVISO: docs/index.md no tiene las marcas <!-- plan:fecha -->",
              file=sys.stderr)
    print(
        f"OK  {len(bloques)} bloques · {sum(len(b['tareas']) for b in bloques)} tareas · "
        f"{len(vistos)}/{len(temas)} temas · final el {final} (faltan {faltan_dias} días)"
    )
    if not meta.get("fecha_confirmada", False):
        print("    ATENCIÓN: meta.fecha_confirmada es false, la fecha es provisoria")
    return 0


if __name__ == "__main__":
    sys.exit(main())
