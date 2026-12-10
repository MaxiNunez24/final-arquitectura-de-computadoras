// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import sidebar from './src/sidebar.json' with { type: 'json' };

// Astro es el sitio entero desde el 10/12/2026. Antes convivía con MkDocs en
// /v2; el último estado con MkDocs quedó en el tag `mkdocs-v1`.
//
// El `base` es el nombre del repo porque GitHub Pages sirve los proyectos en
// un subdirectorio. Sin él, todos los links y assets apuntarían a la raíz del
// dominio y darían 404 en producción.
const base = '/final-arquitectura-de-computadoras'

// Las escenas del motor de animaciones, en el orden del plan de estudio.
// Cada archivo de public/escenas/ registra una o más escenas; el markdown las
// usa con <motor-leccion escena="nombre">.
const ESCENAS = ['memoria-cache', 'interrupciones', 'entrada-salida', 'segmentacion']

export default defineConfig({
  site: 'https://maxinunez24.github.io',
  base,
  // Nota: en el repo de Pensamiento Computacional hizo falta `markdown.gfm`
  // para que las tablas de los .mdx renderizaran. En Astro 6.4.4 esa opción ya
  // está deprecada y avisa por consola, así que acá NO se usa; si aparecen
  // pipes crudos en un .mdx, el remedio va en el processor, no en el config.
  integrations: [
    starlight({
      title: 'Arquitectura de Computadoras — Final',
      locales: {
        root: { label: 'Español', lang: 'es' },
      },
      // practica.css se COPIA desde docs/ en cada corrida de a_astro.py:
      // no editarlo acá. Lo propio de Starlight va en astro.css.
      customCss: ['./src/styles/practica.css', './src/styles/astro.css'],
      // El motor de widgets es JS plano sin dependencias: entra tal cual desde
      // /public. No hace falta portarlo a componentes para que ande.
      head: [
        { tag: 'script', attrs: { src: `${base}/practica.js`, defer: true } },
        { tag: 'script', attrs: { src: `${base}/pestanas.js`, defer: true } },
        // El motor va ANTES que las escenas: con `defer` se ejecutan en orden,
        // y cada escena llama a Motor.registrar() al cargarse.
        { tag: 'script', attrs: { src: `${base}/motor.min.js`, defer: true } },
        ...ESCENAS.map((n) => ({
          tag: 'script',
          attrs: { src: `${base}/escenas/${n}.js`, defer: true },
        })),
      ],
      // Generado desde el `nav` de mkdocs.yml por scripts/a_astro.py.
      sidebar,
    }),
  ],
});
