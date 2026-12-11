/* ------------------------------------------------------------------
   Los capítulos de los videos.

   El HTML lo escribe scripts/gen_videos.py en docs/video.md; acá sólo
   se le enseña al botón a saltar. Mejora progresiva: sin JS los videos
   se reproducen igual, lo único que falta es el salto.

   El tiempo se fija en el primer intento, pero con `preload="none"` el
   navegador todavía no tiene metadata y fijar currentTime antes se
   ignora SIN AVISAR. Por eso, si todavía no sabe la duración, se espera
   a `loadedmetadata` una sola vez. Es la misma trampa del audiolibro.
   ------------------------------------------------------------------ */

(function () {
  "use strict";

  function montar(caja) {
    var vid = caja.querySelector(".vd__el");
    if (!vid) return;

    [].slice.call(caja.querySelectorAll(".vd__cap")).forEach(function (b) {
      b.addEventListener("click", function () {
        var t = parseFloat(b.dataset.t || "0");
        function ir() {
          try { vid.currentTime = t; } catch (e) { /* nada que hacer */ }
          vid.play().catch(function () { /* el navegador puede negarse */ });
        }
        if (isNaN(vid.duration)) {
          vid.addEventListener("loadedmetadata", ir, { once: true });
          vid.load();
        } else {
          ir();
        }
      });
    });

    // El capítulo en curso se marca solo: mirando el video se ve dónde va.
    var caps = [].slice.call(caja.querySelectorAll(".vd__cap"));
    if (!caps.length) return;
    vid.addEventListener("timeupdate", function () {
      var t = vid.currentTime;
      var cual = -1;
      caps.forEach(function (b, i) {
        if (parseFloat(b.dataset.t || "0") <= t) cual = i;
      });
      caps.forEach(function (b, i) { b.classList.toggle("es-ahora", i === cual); });
    });
  }

  function iniciar() {
    [].slice.call(document.querySelectorAll(".vd")).forEach(montar);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", iniciar);
  } else {
    iniciar();
  }
})();
