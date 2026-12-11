/* Esconder el encabezado para ganar pantalla.
 *
 * Portado de pensamiento-computacional (public/header-plegable.js) con los
 * nombres de este proyecto. Acá el para qué es otro: no es dar clase, es
 * LEER EN EL CELULAR. El encabezado y la barra «En esta página» se comen
 * unos 100 px de alto, que en una pantalla de teléfono son media ficha. Con
 * esto se pliegan y vuelven.
 *
 * Cómo: Starlight calcula TODO el layout a partir de dos variables
 * (--sl-nav-height y --sl-mobile-toc-height). Poniéndolas en cero y
 * escondiendo las dos barras, las laterales y el contenido suben solos. No
 * hay una sola posición escrita a mano, así que si Starlight cambia su
 * maquetado esto sigue andando.
 *
 * El estado se recuerda, y se aplica ANTES de pintar con un script en línea
 * en el <head> (ver web/astro.config.mjs): si no, en cada carga se vería el
 * encabezado aparecer y desaparecer.
 */
(function () {
  "use strict";

  var LS = "ac.encabezado";
  var ATRIB = "acSinEncabezado"; // data-ac-sin-encabezado
  var raiz = document.documentElement;

  function escondido() {
    return ATRIB in raiz.dataset;
  }

  function guardar() {
    try {
      localStorage.setItem(LS, escondido() ? "0" : "1");
    } catch (e) {
      /* modo privado: anda igual, no se recuerda */
    }
  }

  function pintar(btn) {
    var off = escondido();
    btn.textContent = off ? "▼" : "▲";
    btn.setAttribute("aria-pressed", off ? "true" : "false");
    // El menú ☰ vive en el encabezado: con el encabezado plegado, en el
    // celular este botón es el ÚNICO camino de vuelta. Conviene que lo diga.
    btn.setAttribute(
      "aria-label",
      off ? "Mostrar el encabezado y el menú" : "Esconder el encabezado"
    );
    btn.title = off
      ? "Mostrar el encabezado y el menú  (Shift + E)"
      : "Esconder el encabezado para ganar pantalla  (Shift + E)";
  }

  function alternar(btn) {
    if (escondido()) delete raiz.dataset[ATRIB];
    else raiz.dataset[ATRIB] = "";
    guardar();
    pintar(btn);
    // Starlight guarda posiciones calculadas al cargar (el índice que resalta
    // la sección visible), y las manijas de las barras se ubican con el alto
    // del encabezado. Al cambiarlo hay que avisarles.
    try {
      window.dispatchEvent(new Event("resize"));
    } catch (e) {
      /* nada */
    }
  }

  function escribiendo(el) {
    if (!el) return false;
    if (el.isContentEditable) return true;
    var tag = el.tagName;
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return true;
    return false;
  }

  function arrancar() {
    if (document.querySelector(".ac-encabezado-btn")) return;

    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "ac-encabezado-btn";
    pintar(btn);
    btn.addEventListener("click", function () {
      alternar(btn);
    });
    document.body.appendChild(btn);

    document.addEventListener("keydown", function (e) {
      if (!e.shiftKey || e.ctrlKey || e.metaKey || e.altKey) return;
      if (e.key !== "E" && e.key !== "e") return;
      if (escribiendo(document.activeElement)) return;
      e.preventDefault();
      alternar(btn);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", arrancar);
  } else {
    arrancar();
  }
})();
