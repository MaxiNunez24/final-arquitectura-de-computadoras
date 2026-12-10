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

## Estado: paridad alcanzada (10/12/2026)

`scripts/a_astro.py` traduce `docs/` a `web/src/content/docs/` en cada build.
**`docs/` sigue siendo la fuente de verdad** y la editan los generadores de
siempre; esto es un paso de build, no una migración de una sola vez. Mientras
los dos sitios convivan, un arreglo de contenido se hace una vez y sale en los
dos.

| | MkDocs | Astro |
|---|---|---|
| Páginas | 40 | **40** |
| Widgets | 46 | **46** |
| Bloques JSON | 46 | **46** |
| Tipos de widget | plan, opciones ×38, camino, armar, ordenar, diagramas, fichas, juego, simulacro | **idéntico** |

Verificado en el navegador, no sólo en el build:

- **261 links internos, 0 rotos** (barrido de las 40 páginas).
- **El camino**: lección completa con los 4 tipos de ejercicio, +90 XP, corona
  guardada en `localStorage`.
- **Quiz**: 50/50 contestando con lo declarado en el YAML, igual que MkDocs.
- **Pestañas**: las 18 agrupaciones, 7 etiquetas en la más larga, una visible
  por vez, con flechas del teclado.
- **121 admoniciones** renderizadas como asides de Starlight.
- Sin desborde horizontal a 375 px.

### Qué resolvió cada choque

| Problema | Solución |
|---|---|
| El JSON de los widgets rompe `.mdx` | Todo el contenido sale en `.md` |
| Las pestañas necesitan un componente, que sólo existe en `.mdx` | HTML propio + `public/pestanas.js`. Sin JS los paneles se ven todos con su etiqueta: el contenido no se pierde |
| `grid cards` de Material | `<div class="tarjetas">` + CSS grid |
| `practica.css` usa variables de Material | Se mapean a las de Starlight en `src/styles/astro.css`, sin tocar el archivo compartido |
| Astro resuelve los `.svg` del markdown como assets de build | El conversor los reescribe a `/public` con el `base` adelante, leído del propio `astro.config.mjs` |
| Los links `.md` de MkDocs | Reescritos según cómo se sirve la página que los contiene: un `index.md` es su propio directorio y NO lleva `../`; una página normal sí. Confundirlos rompió 34 links en la primera corrida |

### Un bug que esto destapó en el sitio viejo

El barrido de links encontró que la página **Contrarreloj** tiene
`<a href="quiz/">`, que desde `/practica/juego/` resuelve a
`/practica/juego/quiz/` y da **404 en el sitio publicado**, no sólo en Astro.
Arreglado en `scripts/gen_practica.py`, así que se corrige en los dos.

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
