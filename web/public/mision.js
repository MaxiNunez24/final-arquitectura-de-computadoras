/* ------------------------------------------------------------------
   La misión: tildar, tapar y progreso.

   La página la escribe scripts/gen_mision.py. Sin JS se ve entera y se
   lee igual —los checkbox son checkbox de verdad—; lo único que agrega
   este archivo es que lo tildado SOBREVIVA y que se pueda tapar «lo
   mínimo» para recitarlo.

   localStorage, clave `ac.mision`:
     { "2026-12-12#0": 1, "RUB-CAC-CORRESPONDENCIAS:3": 1 }

   Una sola bolsa para los bloques y para las claves: las dos cosas son
   «esto ya lo hice» y el progreso las cuenta juntas. La clave de bloque
   lleva la fecha adentro, así que mover un bloque de día no arrastra el
   tilde de otro.
   ------------------------------------------------------------------ */
(function () {
  "use strict";

  var CLAVE = "ac.mision";

  function leer() {
    try {
      return JSON.parse(localStorage.getItem(CLAVE) || "{}") || {};
    } catch (e) {
      return {};
    }
  }

  function guardar(d) {
    try {
      localStorage.setItem(CLAVE, JSON.stringify(d));
    } catch (e) {
      /* modo privado: se sigue usando, pero sin recordar */
    }
  }

  /* Un tema está «asegurado» cuando sus claves están todas tildadas.
     Es la unidad que importa: medio tema no sirve para contestar. */
  function progreso(estado) {
    /* La barra mide SÓLO lo obligatorio: los bloques y «lo mínimo». Las
       rúbricas secundarias son 180 de los 303 tildes de la página; metidas
       en el denominador, hacer un tema entero mueve la barra un 3 % y el
       contador deja de motivar, que es exactamente para lo que está. */
    var cajas = document.querySelectorAll(
      "[data-k]:not(.mi-t__ul--sec [data-k])"
    );
    var hechas = 0;
    cajas.forEach(function (c) {
      if (estado[c.dataset.k]) hechas++;
    });
    var extra = 0;
    document.querySelectorAll(".mi-t__ul--sec [data-k]").forEach(function (c) {
      if (estado[c.dataset.k]) extra++;
    });

    var temas = 0;
    var listos = 0;
    document.querySelectorAll(".mi-t").forEach(function (t) {
      /* Sólo «lo mínimo»: si contara también las secundarias, un tema
         no se daría nunca por asegurado y el contador no diría nada. */
      var cs = t.querySelectorAll(".mi-t__ul:not(.mi-t__ul--sec) [data-k]");
      if (!cs.length) return;
      temas++;
      var todas = true;
      cs.forEach(function (c) {
        if (!estado[c.dataset.k]) todas = false;
      });
      if (todas) listos++;
      t.classList.toggle("mi-t--ok", todas);
    });

    var caja = document.querySelector("[data-mi-progreso]");
    if (!caja) return;
    var pct = cajas.length ? Math.round((100 * hechas) / cajas.length) : 0;
    caja.querySelector(".mi-pr__f").style.width = pct + "%";
    var txt = caja.querySelector(".mi-pr__t");
    if (!hechas) {
      txt.textContent = "Marcá algo para empezar.";
    } else {
      txt.innerHTML =
        "<strong>" + pct + "%</strong> · " + hechas + " de " + cajas.length +
        " · <strong>" + listos + " de " + temas +
        "</strong> temas con «lo mínimo» completo" +
        (extra ? " · +" + extra + " de yapa" : "");
    }
  }

  function montar() {
    var estado = leer();

    document.querySelectorAll("input[type=checkbox][data-k]").forEach(
      function (c) {
        if (estado[c.dataset.k]) c.checked = true;
        c.addEventListener("change", function () {
          var e = leer();
          if (c.checked) e[c.dataset.k] = 1;
          else delete e[c.dataset.k];
          guardar(e);
          progreso(e);
        });
      }
    );

    /* Tapar: esconde el texto de las claves y deja el checkbox. Se recita
       en voz alta y recién después se destapa. Es lo mismo que hace el
       botón de los diagramas, y por la misma razón: reconocer no es
       recordar, y el final se aprueba recordando. */
    document.querySelectorAll(".mi-t__tap").forEach(function (b) {
      b.addEventListener("click", function () {
        var min = b.closest(".mi-t__min");
        var tapado = min.classList.toggle("mi-t__min--tap");
        b.textContent = tapado ? "Destapar" : "Tapar y recitar";
        b.setAttribute("aria-pressed", tapado ? "true" : "false");
      });
    });

    /* El día de hoy, a la vista. El navegador no hace scroll solo y la
       página es larga: sin esto se abre en el sábado aunque sea lunes. */
    var hoy = document.querySelector(".mi-d--hoy");
    if (hoy && !location.hash) {
      hoy.scrollIntoView({ block: "start" });
    }

    progreso(estado);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", montar);
  } else {
    montar();
  }
})();
