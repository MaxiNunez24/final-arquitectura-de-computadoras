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
    anclar(caja, (function () {
      try { return (JSON.parse(datos.textContent) || {}).anexo || []; }
      catch (e) { return []; }
    })());
    caja.dataset.montado = "1";
  }

  // ---- Los vínculos del anexo --------------------------------------
  //
  // El anexo dice «Tabla 3» y hay que poder tocarlo e ir a la tabla 3.
  // El id no viene escrito en el HTML: se lo ponemos acá, buscando cada
  // cosa POR SU CONTENIDO —los encabezados de la tabla, el texto de la
  // fórmula—, no por su posición.
  //
  // Por posición no sirve: la numeración del anexo es la del markdown,
  // y el DOM tiene tablas de más. El cronograma del cauce es un diagrama
  // dibujado como <table>: el audio lo saltea (se narra aparte) y el
  // navegador lo cuenta igual. En segmentación eso ya corre todo en uno.

  function norm(s) {
    return (s || "").replace(/\s+/g, " ").trim();
  }

  function encabezados(tabla) {
    return [].slice.call(tabla.querySelectorAll("th"))
      .map(function (th) { return norm(th.textContent); })
      .filter(Boolean);
  }

  function iguales(a, b) {
    return a.length === b.length && a.every(function (x, i) {
      return x === norm(b[i]);
    });
  }

  function anclar(caja, anexo) {
    if (!anexo || !anexo.length) return;
    // En /audio/ el anexo apunta a OTRA página: ahí no hay nada que
    // resolver ni que limpiar, el link ya es bueno tal como está.
    var primero = caja.querySelector(".audio__nx");
    if (!primero || (primero.getAttribute("href") || "").charAt(0) !== "#") return;
    // El artículo, no la caja: lo que se busca está FUERA del reproductor.
    var raiz = caja.closest(".sl-markdown-content") || document.body;
    var tablas = [].slice.call(raiz.querySelectorAll("table"))
      .filter(function (t) { return !t.closest(".audio"); });
    var textos = [].slice.call(raiz.querySelectorAll("blockquote p, p, li, pre"))
      .filter(function (e) { return !e.closest(".audio"); });
    var usados = [];

    anexo.forEach(function (x) {
      var destino = null;
      if (x.tipo === "tabla") {
        destino = tablas.find(function (t) {
          return usados.indexOf(t) < 0 && iguales(x.cols || [], encabezados(t));
        });
      } else {
        destino = textos.find(function (e) {
          return usados.indexOf(e) < 0 && norm(e.textContent).indexOf(norm(x.texto)) === 0;
        });
        // Varias fórmulas seguidas son UN solo <p> del blockquote: las
        // tres del ejemplo de caché están en el mismo bloque. Si ya se
        // consumió por la primera, se apunta igual ahí, que es donde
        // están. Por eso el segundo intento no exige estar sin usar.
        if (!destino) {
          destino = textos.find(function (e) {
            return norm(e.textContent).indexOf(norm(x.texto)) >= 0;
          });
        }
      }
      if (!destino) return;
      usados.push(destino);
      if (!destino.id) destino.id = x.id;
      // Si ya tenía id propio, el link va al que tenga.
      var a = caja.querySelector('.audio__nx[href$="#' + x.id + '"]');
      if (a && destino.id !== x.id) a.setAttribute("href", "#" + destino.id);
      if (a) a.dataset.resuelto = "1";
    });

    // Lo que no se encontró no puede quedar como un link que no hace nada.
    [].slice.call(caja.querySelectorAll(".audio__nx")).forEach(function (a) {
      if (!a.dataset.resuelto) {
        var s = document.createElement("span");
        s.className = a.className;
        s.textContent = a.textContent;
        a.parentNode.replaceChild(s, a);
      }
    });
  }

  // El navegador ya intentó saltar al ancla ANTES de que existiera: con
  // la página recién cargada desde /audio/ el hash no apunta a nada
  // todavía. Hay que repetir el salto una vez puestos los id.
  function saltarAlHash() {
    if (!location.hash) return;
    var e = document.getElementById(location.hash.slice(1));
    if (e) e.scrollIntoView({ block: "start" });
  }

  function iniciar() {
    [].slice.call(document.querySelectorAll(".audio")).forEach(montar);
    saltarAlHash();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", iniciar);
  } else {
    iniciar();
  }
})();
