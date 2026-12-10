/* ------------------------------------------------------------------
   Pestañas para contenido .md.

   Starlight trae su propio <Tabs>, pero es un componente y los componentes
   sólo existen en .mdx. Este sitio no puede usar .mdx: los 57 widgets llevan
   su JSON embebido en un <script>, y MDX lee esa "{" como expresión JSX y
   rompe el build (ver web/MIGRACION.md).

   Así que las pestañas se emiten como HTML plano desde scripts/a_astro.py y
   se activan acá. Mismo criterio que el resto del sitio: JS plano, sin build.

   Marcado que espera:
     <div class="pest">
       <div class="pest__panel" data-et="Etiqueta" data-sel="1">…</div>
       <div class="pest__panel" data-et="Otra">…</div>
     </div>

   Sin JS, los paneles se ven todos uno debajo del otro con su etiqueta: el
   contenido NO se pierde. Por eso el CSS oculta los no seleccionados recién
   cuando el grupo queda marcado como montado.
   ------------------------------------------------------------------ */

(function () {
  "use strict";

  function montar(grupo) {
    if (grupo.dataset.montado) return;
    var paneles = [].slice.call(grupo.querySelectorAll(":scope > .pest__panel"));
    if (!paneles.length) return;

    var barra = document.createElement("div");
    barra.className = "pest__barra";
    barra.setAttribute("role", "tablist");

    var botones = [];

    function elegir(n) {
      paneles.forEach(function (p, i) {
        var sel = i === n;
        p.hidden = !sel;
        botones[i].setAttribute("aria-selected", sel ? "true" : "false");
        botones[i].tabIndex = sel ? 0 : -1;
      });
    }

    paneles.forEach(function (panel, i) {
      var id = "pest-" + Math.random().toString(36).slice(2, 8);
      panel.id = id;
      panel.setAttribute("role", "tabpanel");

      var b = document.createElement("button");
      b.className = "pest__tab";
      b.type = "button";
      b.textContent = panel.dataset.et || "Pestaña " + (i + 1);
      b.setAttribute("role", "tab");
      b.setAttribute("aria-controls", id);
      b.addEventListener("click", function () { elegir(i); });
      // Flechas izquierda/derecha, como manda el patrón de tablist.
      b.addEventListener("keydown", function (e) {
        var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (!d) return;
        e.preventDefault();
        var n = (i + d + paneles.length) % paneles.length;
        elegir(n);
        botones[n].focus();
      });
      botones.push(b);
      barra.appendChild(b);
    });

    grupo.insertBefore(barra, paneles[0]);
    grupo.dataset.montado = "1";
    elegir(0);
  }

  function iniciar() {
    [].slice.call(document.querySelectorAll(".pest")).forEach(montar);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", iniciar);
  } else {
    iniciar();
  }
})();
