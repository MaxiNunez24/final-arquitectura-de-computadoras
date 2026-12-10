# Migración a Astro — spike del 10/12/2026

Rama `astro`. **No está mergeada a `main` a propósito**: el sitio de MkDocs es
la herramienta de estudio de los 6 días previos al final del 16/12, y no se
toca hasta que esto esté a la par y verificado.

Este documento es el resultado de **probar**, no de estimar a ojo.

## Qué se probó y qué dio

Se levantó Astro 6.4.4 + Starlight 0.39.3 en `web/`, se copió el motor de
widgets **sin modificarle una línea** y se metió un widget real del sitio (el
checkpoint `INL-VN-00`, que tiene JSON con llaves, comillas y acentos).

| Qué | Resultado |
|---|---|
| Admonición `!!!` → `:::caution[...]` | **Anda** (`starlight-aside`) |
| `<p class="fuentes">` (HTML crudo con `class`) | **Anda** |
| `<div class="pract" data-tipo=...>` | **Anda** |
| `<script type="application/json">{…}</script>` | **Anda en `.md`** |
| Lo mismo en **`.mdx`** | **ROMPE EL BUILD** |
| El widget montado y respondiendo en el navegador | **Anda**: 4 opciones, revela la correcta, muestra la explicación, con el CSS tal cual |

### El hallazgo que condiciona todo

En `.mdx`, MDX lee la `{` del JSON como una expresión JSX y el build muere con
`Could not parse expression with acorn`. El archivo que falla quedó guardado
fuera del repo; el error es reproducible poniendo cualquiera de los 57 widgets
en un `.mdx`.

**Conclusión: el contenido tiene que ser `.md`, no `.mdx`.**

Y ahí aparece el conflicto real de esta migración: **las 50 pestañas
(`=== "..."`) necesitan el componente `<Tabs>` de Starlight, que sólo existe en
`.mdx`**. O sea que los dos requisitos se pisan. Las salidas posibles:

1. Un plugin remark propio que convierta `=== "..."` a pestañas en `.md`.
2. Pasar las pestañas a `<details>` y perder el formato de pestañas.
3. Mover los datos de los widgets fuera del markdown, a JSON importado por un
   componente Astro (`<Practica tipo="opciones" datos={datos} />`), y usar
   `.mdx` para todo.

La 3 es la más correcta en Astro y además mejora el diseño actual, pero implica
reescribir los 5 generadores de Python, no sólo traducir sintaxis.

## Lo que falta para la paridad, medido

| Qué | Cuánto hay | Estimado |
|---|---|---|
| Admoniciones a convertir | 152 | 1–2 h (scriptable; MkDocs tiene 12 tipos y Starlight 4, hace falta un mapeo) |
| **Pestañas** | 50 | **2–4 h** (es el problema de arriba) |
| Iconos `:material-*:` | 189 | 30 min |
| `grid cards` | 4 | 30 min |
| Reescribir los 5 generadores | 1.569 líneas de Python | 3–4 h |
| Nav de `mkdocs.yml` → sidebar | 40 páginas | 1 h |
| Diagramas PlantUML y CI | 13 `.puml` + workflow | 2 h |
| Verificación completa (11 fichas, 6 formatos, el camino, móvil) | — | 2–3 h |

**Total: 12 a 18 h de trabajo cuidadoso.** Dos o tres días con foco.

## Dos cosas que conviene saber antes de decidir

**1. El repo de referencia no reemplazó MkDocs: convive con él.**
`pensamiento-computacional-testing-2026/astro.config.mjs` lo dice en un
comentario:

```
/pensamiento-computacional-testing-2026/            → MkDocs (teoría)
/pensamiento-computacional-testing-2026/ejercicios/ → esto (Astro)
```

Ese repo todavía tiene `mkdocs.yml` y `requirements.txt` en la raíz. El patrón
que ya funcionó fue **sumar Astro en un sub-path**, no migrar. Por eso el
`base` de este spike es `/final-arquitectura-de-computadoras/v2`.

**2. `motor-animaciones` no está bloqueado por MkDocs.** Es un ES module sin
dependencias (`"dependencies": null`, `dist/motor.min.js`). Entra en MkDocs con
una línea de `extra_javascript` y `type="module"`, igual que `practica.js`. Lo
que falta para tener animaciones no es cambiar de generador: es escribir las
animaciones.

## Estado de la rama

```
web/
  package.json          astro 6.4.4 + starlight 0.39.3 (mismas versiones que el otro repo)
  astro.config.mjs      base /v2, locale es, carga practica.js desde /public
  src/content.config.ts colección docs de Starlight
  src/content/docs/prueba/widget.md   la prueba de arriba, como fixture
  src/styles/practica.css   copiado sin cambios
  public/practica.js        copiado sin cambios
```

`npm install && npx astro build` pasa limpio. `npx astro preview` sirve en 4321.
