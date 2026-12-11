/* ------------------------------------------------------------------
   Reproductor del audiolibro.

   El <audio controls> y los capítulos los escribe scripts/gen_audio.py
   dentro de la ficha. Este archivo le agrega lo que el control nativo no
   trae y acá sí hace falta:

     · velocidad (1x, 1,25x, 1,5x, 1,75x, 2x) — un tema son 15-20 min
     · lista de capítulos, para saltar a una sección
     · sigue desde donde se dejó, incluso en otro día

   Mejora progresiva, como el resto del sitio: sin JS queda el <audio>
   nativo, que reproduce igual. Lo único que se pierde son los extras.

   Se guarda en localStorage bajo `ac.audio`:
     { "dma": { "t": 123.4 }, "_vel": 1.25 }
   La velocidad es una sola para todo el sitio —es una preferencia de la
   persona, no del tema—; la posición va por tema.
   ------------------------------------------------------------------ */

(function () {
  "use strict";

  var CLAVE = "ac.audio";
  var VELOCIDADES = [1, 1.25, 1.5, 1.75, 2];

  function leer() {
    try { return JSON.parse(localStorage.getItem(CLAVE) || "{}") || {}; }
    catch (e) { return {}; }
  }

  var estado = leer();

  function guardar() {
    try { localStorage.setItem(CLAVE, JSON.stringify(estado)); }
    catch (e) { /* modo privado */ }
  }

  function reloj(s) {
    s = Math.max(0, Math.floor(s || 0));
    var m = Math.floor(s / 60);
    var r = s % 60;
    return m + ":" + (r < 10 ? "0" : "") + r;
  }

  function montar(caja) {
    if (caja.dataset.montado) return;
    var el = caja.querySelector(".audio__el");
    var datos = caja.querySelector(".audio__datos");
    if (!el) return;

    var slug = caja.dataset.slug || "audio";
    var capitulos = [];
    if (datos) {
      try { capitulos = (JSON.parse(datos.textContent) || {}).capitulos || []; }
      catch (e) { capitulos = []; }
    }

    // ---- velocidad --------------------------------------------------
    var vel = estado._vel || 1;
    el.playbackRate = vel;

    var bVel = document.createElement("button");
    bVel.type = "button";
    bVel.className = "audio__b";
    bVel.title = "Velocidad de lectura";

    function pintarVel() {
      bVel.textContent = String(vel).replace(".", ",") + "×";
    }
    pintarVel();

    bVel.addEventListener("click", function () {
      var i = VELOCIDADES.indexOf(vel);
      vel = VELOCIDADES[(i + 1) % VELOCIDADES.length];
      el.playbackRate = vel;
      estado._vel = vel;
      guardar();
      pintarVel();
    });

    // ---- retomar donde se dejó --------------------------------------
    //
    // Se aplica en el primer `play` y no al cargar la página: con
    // preload="none" el navegador todavía no sabe la duración, y fijar
    // currentTime antes de tener metadata lo ignora sin avisar.
    var retomar = (estado[slug] || {}).t || 0;
    var retomado = false;

    el.addEventListener("play", function () {
      if (retomado) return;
      retomado = true;
      // Si quedó a menos de 10 s del final, es que ya lo terminó: arranca
      // de nuevo en vez de reproducir dos segundos y cortar.
      if (retomar > 5 && (!el.duration || retomar < el.duration - 10)) {
        el.currentTime = retomar;
      }
    });

    var ultimo = 0;
    el.addEventListener("timeupdate", function () {
      marcarCapitulo(el.currentTime);
      // Guardar una vez cada 5 s: en cada timeupdate serían 4 escrituras
      // por segundo a localStorage.
      if (Math.abs(el.currentTime - ultimo) < 5) return;
      ultimo = el.currentTime;
      estado[slug] = { t: Math.floor(el.currentTime) };
      guardar();
    });

    el.addEventListener("ended", function () {
      delete estado[slug];
      guardar();
    });

    // ---- capítulos ---------------------------------------------------
    var botones = [];
    var lista = null;

    if (capitulos.length > 1) {
      lista = document.createElement("ol");
      lista.className = "audio__caps";
      lista.hidden = true;

      capitulos.forEach(function (c) {
        var li = document.createElement("li");
        var b = document.createElement("button");
        b.type = "button";
        b.className = "audio__cap";
        b.innerHTML = "";
        var t = document.createElement("span");
        t.className = "audio__cap-t";
        t.textContent = c.titulo;
        var h = document.createElement("span");
        h.className = "audio__cap-h";
        h.textContent = reloj(c.t);
        b.appendChild(t);
        b.appendChild(h);
        b.addEventListener("click", function () {
          el.currentTime = c.t;
          el.play();
        });
        botones.push(b);
        li.appendChild(b);
        lista.appendChild(li);
      });
    }

    function marcarCapitulo(t) {
      if (!botones.length) return;
      var n = -1;
      for (var i = 0; i < capitulos.length; i++) {
        if (capitulos[i].t <= t + 0.25) n = i;
      }
      botones.forEach(function (b, i) {
        b.classList.toggle("es-actual", i === n);
      });
    }

    // ---- barra de controles -------------------------------------------
    var barra = document.createElement("div");
    barra.className = "audio__ctrl";
    barra.appendChild(bVel);

    if (lista) {
      var bCaps = document.createElement("button");
      bCaps.type = "button";
      bCaps.className = "audio__b";
      bCaps.setAttribute("aria-expanded", "false");
      bCaps.textContent = capitulos.length + " capítulos";
      bCaps.addEventListener("click", function () {
        lista.hidden = !lista.hidden;
        bCaps.setAttribute("aria-expanded", lista.hidden ? "false" : "true");
      });
      barra.appendChild(bCaps);
    }

    if (retomar > 5) {
      var aviso = document.createElement("span");
      aviso.className = "audio__aviso";
      aviso.textContent = "quedaste en " + reloj(retomar);
      barra.appendChild(aviso);
    }

    caja.appendChild(barra);
    if (lista) caja.appendChild(lista);
    caja.dataset.montado = "1";
  }

  function iniciar() {
    [].slice.call(document.querySelectorAll(".audio")).forEach(montar);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", iniciar);
  } else {
    iniciar();
  }
})();
