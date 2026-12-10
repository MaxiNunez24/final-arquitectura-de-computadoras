// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import sidebar from './src/sidebar.json' with { type: 'json' };

// Durante la convivencia, las dos mitades comparten el mismo GitHub Pages,
// igual que en pensamiento-computacional-testing-2026:
//   /final-arquitectura-de-computadoras/     → MkDocs (el sitio con el que se
//                                              estudia hoy; no se toca)
//   /final-arquitectura-de-computadoras/v2/  → esto
//
// Si en algún momento Astro pasa a ser el sitio entero, acá se saca el '/v2'
// y se cambia el `publish_dir` del workflow. Nada más.
const base = '/final-arquitectura-de-computadoras/v2';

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
      ],
      // Generado desde el `nav` de mkdocs.yml por scripts/a_astro.py.
      sidebar,
    }),
  ],
});
