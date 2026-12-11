#!/usr/bin/env python3
"""Genera las páginas de docs/practica/ a partir de los YAML de data/.

Lee tres fuentes de verdad y las cruza:

    data/banco-finales.yml  → los enunciados reales y los simulacros
    data/rubricas.yml       → el checklist de "qué tiene que aparecer"
    data/ejercicios.yml     → quiz, afirmaciones falsas y elección de diagrama

Los datos se embeben en cada página dentro de un <script type="application/json">
en vez de servirse como archivo aparte: sin fetch no hay rutas relativas que
romper con use_directory_urls ni pedidos de red, y el ejercicio anda con la
pestaña sin señal. Los widgets los monta docs/assets/javascripts/practica.js.

Uso:  python3 scripts/gen_practica.py
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
import unicodedata
from collections import defaultdict

import yaml

# Las opciones de «elegí el diagrama correcto» son los diagramas de verdad,
# así que este generador los pide prestados al que los dibuja.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gen_diagramas as gd  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
OUT = RAIZ / "docs" / "practica"
DIAGRAMAS = yaml.safe_load(
    (RAIZ / "data" / "diagramas.yml").read_text(encoding="utf-8")
)["diagramas"]

AVISO = (
    "<!-- Generado por scripts/gen_practica.py desde data/*.yml.\n"
    "     No editar a mano: los cambios se pierden en la próxima corrida. -->\n"
)


def cargar(nombre: str) -> dict:
    return yaml.safe_load((DATA / nombre).read_text(encoding="utf-8"))


def slug(texto: str) -> str:
    """Identificador estable a partir del nombre del simulacro.

    Tiene que ser estable entre corridas: es parte de la clave de
    localStorage donde el alumno tiene su simulacro a medio hacer. Por eso
    no se usa el índice de la lista, que se corre al insertar uno nuevo.
    """
    base = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", base.lower())).strip("-")


def widget(tipo: str, ident: str, datos: dict) -> str:
    """Div de montaje + los datos del widget embebidos como JSON.

    Se escapa '<' para que ninguna cadena del YAML pueda cerrar el <script>
    antes de tiempo.
    """
    crudo = json.dumps(datos, ensure_ascii=False, separators=(",", ":"))
    crudo = crudo.replace("<", "\\u003c")
    return (
        f'<div class="pract" data-tipo="{tipo}" data-datos="{ident}"></div>\n'
        f'<script type="application/json" id="{ident}">{crudo}</script>\n'
    )


def lista_temas(temas: dict[str, str]) -> list[dict]:
    return [{"slug": s, "nombre": n} for s, n in temas.items()]


def validar(ejercicios: dict, rubricas: list[dict], temas: dict) -> list[str]:
    """Chequeos sobre los YAML de ejercicios y rúbricas.

    Un índice de `correctas` mal puesto no rompe nada: genera un ejercicio que
    marca como buena una opción equivocada, y se estudia el error como si
    estuviera verificado. Es exactamente el tipo de fallo silencioso que este
    proyecto no se puede permitir, así que el build lo tiene que frenar.
    """
    fallos: list[str] = []
    vistos: set[str] = set()

    for it in ejercicios["opciones"]:
        ide = it["id"]
        if ide in vistos:
            fallos.append(f"{ide}: id repetido")
        vistos.add(ide)

        n = len(it["opciones"])
        if it["tema"] not in temas:
            fallos.append(f"{ide}: tema desconocido {it['tema']!r}")
        if n < 2:
            fallos.append(f"{ide}: tiene {n} opción(es)")
        if not it["correctas"]:
            fallos.append(f"{ide}: sin respuesta correcta")
        for c in it["correctas"]:
            if not 0 <= c < n:
                fallos.append(f"{ide}: correcta {c} fuera de rango (0..{n - 1})")
        if len(set(it["correctas"])) != len(it["correctas"]):
            fallos.append(f"{ide}: índices de correctas repetidos")
        # Una "afirmación falsa" con más de una respuesta no tiene sentido:
        # la consigna dice "una es falsa".
        if it.get("tipo") == "falsa" and len(it["correctas"]) != 1:
            fallos.append(f"{ide}: tipo falsa con {len(it['correctas'])} correctas")
        for i, o in enumerate(it["opciones"]):
            if not (o.get("explicacion") or "").strip():
                fallos.append(f"{ide}: opción {i} sin explicación")
        if not (it.get("fuente") or "").strip():
            fallos.append(f"{ide}: sin cita de fuente")

    for it in ejercicios["diagramas"]:
        ide = it["id"]
        if ide in vistos:
            fallos.append(f"{ide}: id repetido")
        vistos.add(ide)
        n = len(it["opciones"])
        if not 0 <= it["correcta"] < n:
            fallos.append(f"{ide}: correcta {it['correcta']} fuera de rango (0..{n - 1})")
        nombres = [o["svg"] for o in it["opciones"]]
        if len(set(nombres)) != n:
            fallos.append(f"{ide}: el mismo diagrama aparece dos veces como opción")
        for nom in nombres:
            if nom not in DIAGRAMAS:
                fallos.append(f"{ide}: `{nom}` no está en data/diagramas.yml")

    ids_banco = set()
    for r in rubricas:
        if r["tema"] not in temas:
            fallos.append(f"{r['id']}: tema desconocido {r['tema']!r}")
        if not r.get("claves"):
            fallos.append(f"{r['id']}: sin claves")
        ids_banco.update(r.get("aplica_a") or [])

    return fallos


def validar_conceptos(conceptos: dict, temas: dict) -> list[str]:
    """Chequeos de data/conceptos.yml.

    El fallo grave acá es un chip repetido entre `van` y `no_van`: el mismo
    concepto marcado como correcto e incorrecto a la vez enseña que algo
    "depende", cuando en realidad es un error de carga.
    """
    fallos: list[str] = []
    vistos: set[str] = set()

    for a in conceptos["armar"]:
        ide = a["id"]
        if ide in vistos:
            fallos.append(f"{ide}: id repetido")
        vistos.add(ide)
        if a["tema"] not in temas:
            fallos.append(f"{ide}: tema desconocido {a['tema']!r}")
        if len(a["van"]) < 2:
            fallos.append(f"{ide}: menos de 2 conceptos correctos")
        if not a["no_van"]:
            fallos.append(f"{ide}: sin distractores")
        if not (a.get("fuente") or "").strip():
            fallos.append(f"{ide}: sin cita de fuente")

        etiquetas = [c["chip"].strip().lower() for c in a["van"] + a["no_van"]]
        repetidas = {e for e in etiquetas if etiquetas.count(e) > 1}
        for e in repetidas:
            fallos.append(f"{ide}: el chip {e!r} aparece más de una vez")
        for c in a["van"] + a["no_van"]:
            if not (c.get("detalle") or "").strip():
                fallos.append(f"{ide}: el chip {c['chip']!r} no explica qué es")

    for o in conceptos["ordenar"]:
        ide = o["id"]
        if ide in vistos:
            fallos.append(f"{ide}: id repetido")
        vistos.add(ide)
        if o["tema"] not in temas:
            fallos.append(f"{ide}: tema desconocido {o['tema']!r}")
        if len(o["pasos"]) < 3:
            fallos.append(f"{ide}: menos de 3 pasos")
        if len(set(o["pasos"])) != len(o["pasos"]):
            fallos.append(f"{ide}: hay pasos repetidos")
        if not (o.get("fuente") or "").strip():
            fallos.append(f"{ide}: sin cita de fuente")

    return fallos


def main() -> int:
    banco = cargar("banco-finales.yml")
    rubricas = cargar("rubricas.yml")["rubricas"]
    ejercicios = cargar("ejercicios.yml")

    fallos = validar(ejercicios, rubricas, banco["temas"])
    fallos += validar_conceptos(cargar("conceptos.yml"), banco["temas"])
    # Se valida también que los aplica_a apunten a preguntas que existan.
    ids_preguntas = {p["id"] for p in banco["preguntas"]}
    for r in rubricas:
        for qid in r.get("aplica_a") or []:
            if qid not in ids_preguntas:
                fallos.append(f"{r['id']}: aplica_a apunta a {qid}, que no está en el banco")
    if fallos:
        print("ERROR — los YAML no pasan la validación:", file=sys.stderr)
        for f in fallos:
            print(f"  · {f}", file=sys.stderr)
        return 1

    temas: dict[str, str] = banco["temas"]
    preguntas: list[dict] = banco["preguntas"]
    simulacros: list[dict] = banco["simulacros"]

    OUT.mkdir(parents=True, exist_ok=True)

    # --- Índices de rúbricas: por tema y por pregunta ---------------------
    rub_por_tema: dict[str, list[dict]] = defaultdict(list)
    rub_por_pregunta: dict[str, list[dict]] = defaultdict(list)
    for r in rubricas:
        magro = {
            "id": r["id"],
            "titulo": r["titulo"],
            "claves": r["claves"],
            "fuente": r.get("fuente", ""),
            "extension": r.get("extension", ""),
        }
        rub_por_tema[r["tema"]].append(magro)
        for qid in r.get("aplica_a") or []:
            rub_por_pregunta[qid].append(magro)

    sin_rubrica = sorted(t for t in temas if t not in rub_por_tema)

    # --- Enunciado → id de pregunta ---------------------------------------
    # Los incisos de los simulacros SON las preguntas del banco: salen de los
    # mismos archivos. Cruzándolos podemos ofrecer al corregir la rúbrica del
    # inciso concreto en vez de las 5 del tema.
    def palabras(texto: str) -> set[str]:
        base = unicodedata.normalize("NFKD", texto.lower())
        base = base.encode("ascii", "ignore").decode()
        # Se descartan las de 3 letras o menos: artículos y preposiciones no
        # aportan nada al parecido y sí ensucian el coeficiente.
        return {w for w in re.findall(r"[a-z0-9]+", base) if len(w) > 3}

    redacciones: list[tuple[set[str], str]] = []
    for p in preguntas:
        redacciones.append((palabras(p["enunciado"]), p["id"]))
        for v in p.get("variantes") or []:
            redacciones.append((palabras(v["enunciado"]), p["id"]))

    def rubricas_del_inciso(enunciado: str, tema: str) -> list[dict]:
        """Rúbricas de la pregunta que más se parece al inciso.

        Jaccard sobre el vocabulario. Con 0,5 alcanza: las redacciones de un
        mismo punto entre años difieren en el verbo y poco más. Si no llega,
        se devuelve vacío y el JS cae a mostrar las del tema.
        """
        mias = palabras(enunciado)
        if not mias:
            return []
        mejor, puntaje = None, 0.0
        for otras, qid in redacciones:
            union = mias | otras
            if not union:
                continue
            j = len(mias & otras) / len(union)
            if j > puntaje:
                mejor, puntaje = qid, j
        if mejor and puntaje >= 0.5 and rub_por_pregunta.get(mejor):
            return rub_por_pregunta[mejor]
        return []

    # ------------------------------------------------------------------
    # 1) Simulacro cronometrado
    # ------------------------------------------------------------------
    sims = []
    for s in simulacros:
        if not s.get("completo"):
            continue
        sims.append({
            "id": s.get("id") or slug(s["nombre"]),
            "nombre": s["nombre"],
            "fecha": s.get("fecha", ""),
            "nota": " ".join((s.get("nota") or "").split()),
            "puntos": [
                {
                    "numero": p["numero"],
                    "titulo": p.get("titulo", ""),
                    "incisos": [
                        {
                            "letra": inc.get("letra", ""),
                            "enunciado": " ".join(inc["enunciado"].split()),
                            "tema": inc["tema"],
                            "tema_nombre": temas.get(inc["tema"], inc["tema"]),
                            # Vacío = el JS cae a las rúbricas del tema
                            "rubricas": rubricas_del_inciso(
                                inc["enunciado"], inc["tema"]
                            ),
                        }
                        for inc in p["incisos"]
                    ],
                }
                for p in s["puntos"]
            ],
        })

    n_incisos = sum(len(p["incisos"]) for s in sims for p in s["puntos"])

    (OUT / "simulacro.md").write_text(
        AVISO
        + "# Simulacro cronometrado\n\n"
        f"Los **{len(sims)} finales completos** del banco, con **reloj de 3 horas**, "
        "una sola entrega y **sin corrección automática**. Al entregar aparece la "
        "rúbrica de cada inciso para que te corrijas vos.\n\n"
        '!!! danger "Esto es lo más parecido al examen que hay en el sitio"\n'
        "    El final se pierde por no poder **redactar** en el tiempo, no por no "
        "entender. Hacelo **a mano en papel** si podés, y usá el reloj de acá "
        "sólo para cronometrar. Si escribís en el cuadro de texto, no uses "
        "corrector ni busques nada: no vas a tener nada de eso en la mesa.\n\n"
        + widget("simulacro", "d-sim", {
            "simulacros": sims,
            "rubricas": dict(rub_por_tema),
        })
        + "\n"
        '<p class="fuentes">Fuente: <code>data/banco-finales.yml</code> '
        "(enunciados textuales de <code>fuentes/Finales/</code>) y "
        "<code>data/rubricas.yml</code>.</p>\n",
        encoding="utf-8",
    )

    # ------------------------------------------------------------------
    # 2) Fichas de recuperación activa
    # ------------------------------------------------------------------
    fichas = []
    for p in preguntas:
        fichas.append({
            "id": p["id"],
            "tema": p["tema"],
            "tema_nombre": temas.get(p["tema"], p["tema"]),
            "enunciado": " ".join(p["enunciado"].split()),
            "fechas": p.get("fechas") or [],
            "variantes": len(p.get("variantes") or []),
            "rubricas": rub_por_pregunta.get(p["id"], []),
        })

    con_rub = sum(1 for f in fichas if f["rubricas"])

    (OUT / "fichas.md").write_text(
        AVISO
        + "# Fichas de recuperación activa\n\n"
        f"Las **{len(fichas)} preguntas canónicas** del banco, una por vez. "
        "Leés el enunciado, **contestás de memoria en voz alta o en papel**, y "
        "recién ahí das vuelta la ficha para ver qué tenía que aparecer.\n\n"
        '!!! tip "Leer la respuesta antes de intentarla no sirve"\n'
        "    El efecto de recuperación activa viene de **fallar intentando**. Si "
        "mirás el dorso primero, esto se convierte en un resumen más.\n\n"
        f"**{con_rub} de {len(fichas)}** fichas tienen rúbrica cargada. El resto "
        "manda a la ficha del tema.\n\n"
        + widget("fichas", "d-fichas", {
            "fichas": fichas,
            "temas": lista_temas(temas),
            "base": "../../",
        })
        + "\n"
        '<p class="fuentes">Fuente: <code>data/banco-finales.yml</code> y '
        "<code>data/rubricas.yml</code>.</p>\n",
        encoding="utf-8",
    )

    # ------------------------------------------------------------------
    # 3) y 4) Opción múltiple  ·  Afirmación falsa
    # ------------------------------------------------------------------
    def items_de(tipo: str) -> list[dict]:
        out = []
        for it in ejercicios["opciones"]:
            if it.get("tipo", "multiple") != tipo:
                continue
            out.append({
                "id": it["id"],
                "tema": it["tema"],
                "tema_nombre": temas.get(it["tema"], it["tema"]),
                "consigna": " ".join(it["consigna"].split()),
                "opciones": [
                    {
                        "texto": " ".join(o["texto"].split()),
                        "explicacion": " ".join((o.get("explicacion") or "").split()),
                    }
                    for o in it["opciones"]
                ],
                "correctas": it["correctas"],
                "fuente": it.get("fuente", ""),
            })
        return out

    multiples = items_de("multiple")
    falsas = items_de("falsa")

    def temas_cubiertos(items: list[dict]) -> list[dict]:
        usados = {i["tema"] for i in items}
        return [t for t in lista_temas(temas) if t["slug"] in usados]

    (OUT / "quiz.md").write_text(
        AVISO
        + "# Quiz conceptual\n\n"
        f"**{len(multiples)} preguntas** de opción múltiple para chequear "
        "concepto rápido. Algunas tienen **más de una respuesta correcta**: el "
        "widget te avisa cuando es el caso.\n\n"
        '!!! warning "Esto no reemplaza escribir"\n'
        "    Reconocer la respuesta correcta entre cuatro es **mucho más fácil** "
        "que producirla en una hoja en blanco. Sirve para detectar agujeros, no "
        "para saber si estás listo. Para eso está el "
        "[simulacro](simulacro.md).\n\n"
        + widget("opciones", "d-quiz", {
            "items": multiples,
            "temas": temas_cubiertos(multiples),
        })
        + "\n"
        '<p class="fuentes">Fuente: <code>data/ejercicios.yml</code>. Cada ítem '
        "cita al pie la filmina de la que salen sus opciones.</p>\n",
        encoding="utf-8",
    )

    (OUT / "afirmaciones.md").write_text(
        AVISO
        + "# Detectá la afirmación falsa\n\n"
        f"**{len(falsas)} ejercicios**: tres o cuatro afirmaciones sobre un tema, "
        "**una es falsa**. Entrena la lectura crítica que piden los enunciados "
        "que dicen *analice* y *compare*.\n\n"
        '!!! info "Por qué este formato"\n'
        "    Las afirmaciones falsas de acá no son inventadas: son cosas que la "
        "teoría **sí dice**, puestas donde no corresponden —la ventaja de "
        "`write-through` atribuida a `write-back`, el registro `ISR` donde va el "
        "`IRR`—. Son exactamente los cruces que se hacen bajo presión a las dos "
        "horas y media de examen.\n\n"
        + widget("opciones", "d-falsas", {
            "items": falsas,
            "temas": temas_cubiertos(falsas),
        })
        + "\n"
        '<p class="fuentes">Fuente: <code>data/ejercicios.yml</code>.</p>\n',
        encoding="utf-8",
    )

    # ------------------------------------------------------------------
    # 7) ¿Qué no puede faltar? — armar respuestas y ordenar secuencias
    # ------------------------------------------------------------------
    conceptos = cargar("conceptos.yml")

    def chip(c: dict) -> dict:
        return {
            "chip": " ".join(c["chip"].split()),
            "detalle": " ".join((c.get("detalle") or "").split()),
        }

    armar = [{
        "id": a["id"],
        "tema": a["tema"],
        "tema_nombre": temas.get(a["tema"], a["tema"]),
        "pregunta": " ".join(a["pregunta"].split()),
        "van": [chip(c) for c in a["van"]],
        "no_van": [chip(c) for c in a["no_van"]],
        "fuente": a.get("fuente", ""),
    } for a in conceptos["armar"]]

    ordenar = [{
        "id": o["id"],
        "tema": o["tema"],
        "tema_nombre": temas.get(o["tema"], o["tema"]),
        "consigna": " ".join(o["consigna"].split()),
        "pasos": [" ".join(p.split()) for p in o["pasos"]],
        "fuente": o.get("fuente", ""),
    } for o in conceptos["ordenar"]]

    n_chips = sum(len(a["van"]) + len(a["no_van"]) for a in armar)

    (OUT / "conceptos.md").write_text(
        AVISO
        + "# ¿Qué no puede faltar?\n\n"
        f"**{len(armar)} respuestas para armar** con {n_chips} conceptos, y "
        f"**{len(ordenar)} secuencias para ordenar**. Cubre los "
        f"{len(set(a['tema'] for a in armar))} temas.\n\n"
        '!!! tip "Para memoria visual y de repetición"\n'
        "    En vez de leer la respuesta, la **armás**: tocás los conceptos que "
        "van y dejás afuera los que no. Es lo mismo que te va a pedir la hoja en "
        "blanco, pero con las piezas a la vista.\n\n"
        "## Armá la respuesta\n\n"
        "Tocá los conceptos que **sí tienen que aparecer**. Tocalos de nuevo "
        "para sacarlos. Con mouse también podés arrastrarlos.\n\n"
        + widget("armar", "d-armar", {
            "items": armar,
            "temas": [t for t in lista_temas(temas)
                      if t["slug"] in {a["tema"] for a in armar}],
        })
        + "\n## Ordená la secuencia\n\n"
        "Arrastrá desde el `⠿` —anda con el dedo— o usá las flechas.\n\n"
        + widget("ordenar", "d-ordenar", {"items": ordenar})
        + "\n"
        '!!! danger "De dónde salen los que NO van"\n'
        "    Los conceptos incorrectos **no están inventados**: son reales, de "
        "otro tema o de otra pregunta del mismo tema, puestos donde no "
        "corresponden. Por eso confunden, y por eso enseñan: al corregir, cada "
        "uno te dice a dónde pertenece de verdad.\n\n"
        '<p class="fuentes">Fuente: <code>data/conceptos.yml</code>, derivado de '
        "<code>data/rubricas.yml</code>. Cada ejercicio cita al pie la filmina "
        "de origen.</p>\n",
        encoding="utf-8",
    )

    # ------------------------------------------------------------------
    # 6) Contrarreloj — modo arcade sobre las mismas preguntas
    # ------------------------------------------------------------------
    # No agrega contenido: reusa los ítems de quiz y afirmaciones falsas.
    # Lo único que cambia es el envoltorio —vidas, reloj, racha— porque el
    # problema que resuelve no es de material sino de arrancar.
    arcade = multiples + falsas

    (OUT / "juego.md").write_text(
        AVISO
        + "# Contrarreloj\n\n"
        f"**{len(arcade)} preguntas**, 3 vidas y reloj. Cada acierto seguido sube "
        "el multiplicador; cada error te saca una vida. Una partida dura **2 o 3 "
        "minutos**.\n\n"
        '!!! tip "Para qué está esto"\n'
        "    Para los días en que **cuesta arrancar**. Sentarse a estudiar caché "
        "es una decisión; apretar «Jugar» no. Sirve para los ratos muertos, para "
        "entrar en calor antes del bloque largo, y para descubrir qué tema te "
        "hace perder vidas.\n\n"
        '!!! warning "Lo que este juego NO entrena"\n'
        "    **Redactar.** Reconocer la opción correcta entre cuatro, contra "
        "reloj, es un músculo distinto del de escribir una carilla a mano. El "
        "final se aprueba con lo segundo. Si el juego te saca tiempo de "
        "[escribir respuestas](simulacro.md), está jugando en contra.\n\n"
        "    Regla simple: **jugá antes de estudiar, no en lugar de estudiar**.\n\n"
        + widget("juego", "d-juego", {
            "items": arcade,
            "temas": temas_cubiertos(arcade),
            "base": "../../",
        })
        + "\n"
        '<p class="fuentes">Fuente: <code>data/ejercicios.yml</code>, los mismos '
        # Ojo con el `../`: esta página se sirve en /practica/juego/, así que
        # un href="quiz/" a secas cuelga de ahí y da 404. Estuvo roto en el
        # sitio publicado hasta que lo encontró el barrido de links de la
        # migración a Astro.
        "ítems de <a href=\"../quiz/\">quiz</a> y "
        "<a href=\"../afirmaciones/\">afirmaciones falsas</a>, con cita al pie en "
        "cada uno.</p>\n",
        encoding="utf-8",
    )

    # ------------------------------------------------------------------
    # 5) Elegí el diagrama correcto
    # ------------------------------------------------------------------
    # Las opciones son LOS DIAGRAMAS DEL SITIO, no las miniaturas viejas de
    # PlantUML. Aquéllas eran una captura de 1000 px metida en un tercio de
    # pantalla: ilegibles, y encima las tres se parecían entre sí, que es
    # justo lo contrario de lo que el ejercicio quiere entrenar. Las formas
    # —pirámide, cuadrícula, lazo, columnas, diagonal— se distinguen de un
    # vistazo, que es de lo que se trata.
    #
    # Las descripciones van escondidas por CSS: si estuvieran abiertas, la
    # miniatura mediría una pantalla y además regalaría la respuesta.
    #
    # Al contestar se muestra además **la versión de la cátedra** del
    # diagrama correcto, cuando la tiene: es la forma que el profesor va a
    # esperar en la hoja.
    difs = []
    for it in ejercicios["diagramas"]:
        opciones = []
        for o in it["opciones"]:
            nom = o["svg"]
            opciones.append({"html": gd.diagrama_html(nom, DIAGRAMAS[nom],
                                                      con_fuente=False)})
        correcto = it["opciones"][it["correcta"]]["svg"]
        difs.append({
            "id": it["id"],
            "tema": it["tema"],
            "tema_nombre": temas.get(it["tema"], it["tema"]),
            "consigna": " ".join(it["consigna"].split()),
            "opciones": opciones,
            "correcta": it["correcta"],
            "explicacion": " ".join(it["explicacion"].split()),
            "oficial": gd.oficial_html(DIAGRAMAS[correcto]),
            "fuente": it.get("fuente", ""),
        })

    (OUT / "diagramas.md").write_text(
        AVISO
        + "# Elegí el diagrama correcto\n\n"
        f"**{len(difs)} ejercicios** de memoria visual sobre los 13 diagramas del "
        "sitio. Se te da el concepto y elegís cuál es su esquema.\n\n"
        '!!! tip "Para qué sirve"\n'
        "    Varios enunciados arrancan con **«esquematice y describa»**. Si el "
        "dibujo no te sale solo, la respuesta empieza mal. Acá el objetivo es que "
        "reconozcas la **forma** del diagrama antes de tener que reproducirla.\n\n"
        '!!! tip "Al contestar aparece la versión de la cátedra"\n'
        "    Donde el diagrama tiene su versión oficial redibujada, se muestra "
        "junto con la explicación. Es la forma que el profesor dio en clase y "
        "la que va a esperar ver en la hoja.\n\n"
        + widget("diagramas", "d-difs", {"items": difs})
        + "\n"
        '<p class="fuentes">Fuente: <code>data/ejercicios.yml</code> y '
        "<code>data/diagramas.yml</code>.</p>\n",
        encoding="utf-8",
    )

    # ------------------------------------------------------------------
    # 8) EL CAMINO — la ruta de unidades, estilo Duolingo
    # ------------------------------------------------------------------
    # No agrega contenido nuevo: junta TODO lo que ya existe (quiz,
    # afirmaciones, chips, secuencias, diagramas y los checkpoints que hasta
    # ahora sólo vivían dentro de las fichas) y lo reparte en unidades y
    # lecciones cortas.
    #
    # El orden de las unidades NO es criterio propio: sale de data/plan.yml,
    # que a su vez ordena por frecuencia real en el banco de finales. Lo más
    # tomado se estudia primero, así que también se juega primero.
    plan = cargar("plan.yml")
    orden_temas: list[str] = []
    for b in plan["bloques"]:
        for s in b.get("temas") or []:
            if s in temas and s not in orden_temas:
                orden_temas.append(s)
    for s in temas:  # por si un tema quedara fuera del plan
        if s not in orden_temas:
            orden_temas.append(s)

    inline = cargar("inline.yml")

    # Los checkpoints inline son opción múltiple igual que el quiz, pero
    # hasta ahora sólo se veían leyendo la ficha. Acá entran al mazo.
    tareas_por_tema: dict[str, list[dict]] = defaultdict(list)

    for it in multiples + falsas:
        tareas_por_tema[it["tema"]].append({
            "t": "op",
            "id": it["id"],
            "consigna": it["consigna"],
            "opciones": it["opciones"],
            "correctas": it["correctas"],
            "fuente": it["fuente"],
        })

    for bloque in inline["checkpoints"]:
        for n, p in enumerate(bloque["preguntas"]):
            tareas_por_tema[bloque["tema"]].append({
                "t": "op",
                "id": f"{bloque['id']}.{n}",
                "consigna": " ".join(p["consigna"].split()),
                "opciones": [
                    {
                        "texto": " ".join(o["texto"].split()),
                        "explicacion": " ".join(o["explicacion"].split()),
                    }
                    for o in p["opciones"]
                ],
                "correctas": p["correctas"],
                "fuente": p.get("fuente", ""),
            })

    for a in armar:
        tareas_por_tema[a["tema"]].append({
            "t": "armar",
            "id": a["id"],
            "consigna": a["pregunta"],
            "van": a["van"],
            "no_van": a["no_van"],
            "fuente": a["fuente"],
        })

    for o in ordenar:
        tareas_por_tema[o["tema"]].append({
            "t": "ordenar",
            "id": o["id"],
            "consigna": o["consigna"],
            "pasos": o["pasos"],
            "fuente": o["fuente"],
        })

    for d in difs:
        tareas_por_tema[d["tema"]].append({
            "t": "diag",
            "id": d["id"],
            "consigna": d["consigna"],
            "opciones": d["opciones"],
            "correcta": d["correcta"],
            "explicacion": d["explicacion"],
            # La versión de la cátedra también va al camino: es donde más
            # se practica, y es la forma que el profesor espera en la hoja.
            "oficial": d["oficial"],
            "fuente": d["fuente"],
        })

    POR_LECCION = 5
    unidades = []
    for n, s in enumerate(orden_temas, 1):
        pool = tareas_por_tema[s]
        if not pool:
            continue
        # El reparto en lecciones se hace ACÁ y va explícito en el JSON.
        #
        # La primera versión lo hacía en el JS repartiendo por salto
        # (i, i+L, i+2L…) sobre un pool intercalado por tipo, y se degradaba
        # justo en el caso más común: cuando la cantidad de lecciones coincide
        # con la cantidad de tipos disponibles, el salto cae siempre sobre el
        # mismo tipo y una lección sale entera de chips. Repartir con un
        # contador único que recorre tipo por tipo balancea las dos cosas a la
        # vez: el tamaño de cada lección y su mezcla de formatos.
        por_tipo: dict[str, list[dict]] = defaultdict(list)
        for x in pool:
            por_tipo[x["t"]].append(x)

        n_lec = max(2, round(len(pool) / POR_LECCION))
        cubos: list[list[dict]] = [[] for _ in range(n_lec)]
        i = 0
        for t in ("op", "armar", "ordenar", "diag"):
            for x in por_tipo[t]:
                cubos[i % n_lec].append(x)
                i += 1

        unidades.append({
            "n": n,
            "slug": s,
            "nombre": temas[s],
            "lecciones": cubos,
        })

    n_tareas = sum(len(l) for u in unidades for l in u["lecciones"])
    n_lecciones = sum(len(u["lecciones"]) for u in unidades)

    (OUT / "camino.md").write_text(
        AVISO
        + "# El camino\n\n"
        f"**{len(unidades)} unidades, {n_lecciones} lecciones, {n_tareas} "
        "ejercicios.** Una lección son 4 o 5 ejercicios y dura **2 o 3 "
        "minutos**. Terminás una, y el camino ya sabe cuál sigue.\n\n"
        '!!! tip "Para qué está esto"\n'
        "    El resto de la práctica te hace **elegir**: qué tema, qué formato, "
        "cuánto. Elegir cansa, y el día que cansa no abrís nada. Acá hay **un "
        "solo botón**: seguir. El orden de las unidades sale del "
        "[plan de estudio](../plan.md), que ordena por "
        "[frecuencia real en los finales](../finales/frecuencia.md).\n\n"
        '!!! warning "Lo que el camino NO entrena"\n'
        "    **Redactar.** Acá reconocés y ordenás; el final se aprueba "
        "**escribiendo cinco respuestas a mano en 3 horas**. Por eso, cuando "
        "cumplís la meta del día, el camino deja de pedirte lecciones y te manda "
        "a [escribir](simulacro.md). Hacele caso.\n\n"
        + widget("camino", "d-camino", {
            "unidades": unidades,
            "base": "../../",
        })
        + "\n"
        '<p class="fuentes">Fuente: los mismos <code>data/ejercicios.yml</code>, '
        "<code>data/conceptos.yml</code> e <code>data/inline.yml</code> del resto "
        "de la práctica. Cada ejercicio cita al pie su filmina. El orden de las "
        "unidades: <code>data/plan.yml</code>.</p>\n",
        encoding="utf-8",
    )

    # ------------------------------------------------------------------
    # Portada de la sección
    # ------------------------------------------------------------------
    faltantes = ""
    if sin_rubrica:
        filas = "\n".join(
            f"    - **{temas[s]}** — al corregir, el simulacro manda a la ficha"
            for s in sin_rubrica
        )
        faltantes = (
            '\n!!! warning "Temas todavía sin rúbrica"\n'
            "    Estos temas no tienen cargado el checklist de autocorrección:\n\n"
            f"{filas}\n"
        )

    (OUT / "index.md").write_text(
        AVISO
        + "# Práctica\n\n"
        "La parte del sitio donde **producís** en vez de leer. Todo corre en el "
        "navegador y el progreso se guarda **en este dispositivo**: si abrís el "
        "sitio en la compu, arrancás de cero.\n\n"
        '!!! tip "Si no sabés por dónde empezar, empezá por El camino"\n'
        "    Es la misma práctica de siempre repartida en **lecciones cortas**: "
        f"{len(unidades)} unidades, {n_lecciones} lecciones y {n_tareas} "
        "ejercicios. Tiene un solo botón, y él sabe cuál sigue.\n\n"
        '<div class="grid cards" markdown>\n\n'
        "- :material-map-marker-path: **[El camino](camino.md)**\n\n"
        f"    {n_lecciones} lecciones cortas con corazones, XP, racha y coronas. "
        "El orden de las unidades lo pone el plan de estudio.\n\n"
        "- :material-shape-plus: **[¿Qué no puede faltar?](conceptos.md)**\n\n"
        f"    {len(armar)} respuestas para armar con chips y {len(ordenar)} "
        "secuencias para ordenar arrastrando.\n\n"
        "- :material-gamepad-variant: **[Contrarreloj](juego.md)**\n\n"
        f"    Partida de 2 minutos: {len(arcade)} preguntas, 3 vidas y racha. "
        "Para los días en que cuesta arrancar.\n\n"
        "- :material-timer: **[Simulacro cronometrado](simulacro.md)**\n\n"
        f"    {len(sims)} finales completos, 3 horas reloj, rúbrica al entregar.\n\n"
        "- :material-cards: **[Fichas de recuperación activa](fichas.md)**\n\n"
        f"    {len(fichas)} preguntas reales, una por vez, de memoria.\n\n"
        "- :material-help-circle: **[Quiz conceptual](quiz.md)**\n\n"
        f"    {len(multiples)} preguntas de opción múltiple.\n\n"
        "- :material-alert-circle: **[Detectá la afirmación falsa](afirmaciones.md)**\n\n"
        f"    {len(falsas)} ejercicios de lectura crítica.\n\n"
        "- :material-image-search: **[Elegí el diagrama correcto](diagramas.md)**\n\n"
        f"    {len(difs)} ejercicios de memoria visual.\n\n"
        "</div>\n\n"
        "## En qué orden usarlas\n\n"
        "Leés la [ficha del tema](../temas/index.md), y recién después venís acá. "
        "El quiz y las afirmaciones sirven para **detectar agujeros** en un rato "
        "muerto; las fichas, para **producir de memoria**; el simulacro, para "
        "saber si llegás con el tiempo. Reconocer no es lo mismo que redactar: "
        "sólo el simulacro y las fichas te dicen si podés escribir la respuesta.\n\n"
        "## Cómo está hecho\n\n"
        "No hay servidor ni corrección automática de texto: los datos salen de "
        "`data/banco-finales.yml`, `data/rubricas.yml` y `data/ejercicios.yml`, "
        "y los arma `scripts/gen_practica.py`. Para agregar ejercicios se editan "
        "esos YAML y se corre el script.\n\n"
        '!!! danger "Los distractores tampoco se inventan"\n'
        "    La [regla número uno](../index.md) también rige acá. Las opciones "
        "incorrectas de un quiz son afirmaciones que **la teoría sí hace**, "
        "puestas donde no corresponden. Por eso **no hay ejercicios de cálculo** "
        "salvo donde la cátedra desarrolla el cálculo: ver "
        "[TODOs](../todos.md).\n"
        + faltantes,
        encoding="utf-8",
    )

    print(
        f"OK  {len(sims)} simulacros ({n_incisos} incisos) · {len(fichas)} fichas "
        f"({con_rub} con rúbrica) · {len(multiples)} quiz · {len(falsas)} falsas · "
        f"{len(difs)} diagramas · camino: {len(unidades)} unidades, "
        f"{n_lecciones} lecciones, {n_tareas} ejercicios"
    )
    if sin_rubrica:
        print("    sin rúbrica todavía: " + ", ".join(sin_rubrica))
    return 0


if __name__ == "__main__":
    sys.exit(main())
