/* ------------------------------------------------------------------
   «Armá el diagrama»: el modo de arrastrar.

   No agrega contenido. Toma un diagrama que YA está en la ficha —el que
   genera scripts/gen_diagramas.py desde data/diagramas.yml—, le borra
   los rótulos, los tira mezclados en una bandeja y hay que volver a
   ponerlos en su lugar. Es la misma información, pero recuperada en vez
   de reconocida, que es lo que entrena un final escrito.

   Por qué está separado de diagramas.js: aquél es el plegado de las
   descripciones y se carga siempre; esto es un modo aparte y más
   pesado. Los dos se montan sobre el mismo HTML y se coordinan por la
   clase `dg--armando`, que diagramas.js respeta.

   DECISIONES QUE CONVIENE NO DESHACER

   · **Tocar y tocar, no arrastrar.** El sitio se lee desde el celular:
     arrastrar con el dedo pelea con el scroll de la página. La
     interacción principal es tocar la ficha y después tocar el hueco.
     El arrastre nativo de HTML5 está además, para el escritorio.
   · **Se comparan TEXTOS, no posiciones.** Varios diagramas repiten un
     rótulo (las etapas del cauce, por ejemplo). Comparando por texto,
     poner la «F» de la fila 2 en la fila 1 es correcto, porque dice lo
     mismo. Comparar por identidad de ficha marcaría un error que no es.
   · **La chapita (.dg__c) se queda.** «SRAM · 1's–10's ns · KB–MB» es
     la pista con la que se reconstruye la pirámide. Sin ella el
     ejercicio es adivinar.
   · **El eco gigante se esconde.** Es la marca de agua con la sigla:
     dejarla puesta sería dar la respuesta en 3 rem de alto.
   ------------------------------------------------------------------ */

(function () {
  "use strict";

  var MINIMO = 3;   // con menos rótulos el ejercicio no tiene gracia

  function mezclar(a) {
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  function montar(fig) {
    if (fig.dataset.armable) return;

    var rotulos = [].slice.call(fig.querySelectorAll(".dg__r"));
    if (rotulos.length < MINIMO) return;
    fig.dataset.armable = "1";

    var ctrl = fig.querySelector(".dg__ctrl");
    if (!ctrl) return;

    var boton = document.createElement("button");
    boton.type = "button";
    boton.className = "dg__ctrl-b dg__ctrl-b--armar";
    boton.textContent = "Armá el diagrama";
    boton.title = "Borra los rótulos y hay que volver a ponerlos en su lugar";
    ctrl.appendChild(boton);

    var armando = false;
    var huecos = [];
    var bandeja = null;
    var pie = null;
    var elegida = null;

    function soltar(ficha) {
      if (!ficha) return;
      ficha.classList.remove("es-elegida");
      if (elegida === ficha) elegida = null;
    }

    function elegir(ficha) {
      if (elegida === ficha) { soltar(ficha); return; }
      soltar(elegida);
      elegida = ficha;
      ficha.classList.add("es-elegida");
    }

    // Poner una ficha en un hueco. Si el hueco ya tenía otra, vuelve a la
    // bandeja: nunca se pierde una ficha ni se tapa a otra.
    function poner(hueco, ficha) {
      var previa = hueco.querySelector(".dg__ficha");
      if (previa) bandeja.appendChild(previa);
      hueco.appendChild(ficha);
      hueco.classList.add("esta-lleno");
      hueco.classList.remove("es-ok", "es-mal");
      soltar(ficha);
      revisarCompleto();
    }

    function devolver(ficha) {
      var hueco = ficha.closest(".dg__hueco");
      bandeja.appendChild(ficha);
      if (hueco) hueco.classList.remove("esta-lleno", "es-ok", "es-mal");
      soltar(ficha);
      revisarCompleto();
    }

    function revisarCompleto() {
      var faltan = huecos.filter(function (h) {
        return !h.querySelector(".dg__ficha");
      }).length;
      pie.querySelector(".dg__corregir").disabled = faltan > 0;
      pie.querySelector(".dg__faltan").textContent = faltan === 0
        ? "Están todos puestos."
        : (faltan === 1 ? "Falta 1 rótulo." : "Faltan " + faltan + " rótulos.");
    }

    function corregir() {
      var bien = 0;
      huecos.forEach(function (h) {
        var f = h.querySelector(".dg__ficha");
        var ok = !!f && f.textContent === h.dataset.ok;
        h.classList.toggle("es-ok", ok);
        h.classList.toggle("es-mal", !ok);
        if (ok) bien++;
      });
      var n = huecos.length;
      var marca = pie.querySelector(".dg__marca");
      marca.textContent = bien + " de " + n + " en su lugar.";
      marca.className = "dg__marca " + (bien === n ? "es-ok" : "es-mal");
      if (bien < n) {
        marca.textContent += " Los rojos están mal: tocalos para sacarlos y probá de nuevo.";
      }
    }

    function entrar() {
      armando = true;
      fig.classList.add("dg--armando");
      boton.textContent = "Salir del armado";

      bandeja = document.createElement("div");
      bandeja.className = "dg__bandeja";
      bandeja.setAttribute("aria-label", "Rótulos para colocar");

      var textos = [];
      rotulos.forEach(function (r) {
        var t = r.textContent.trim();
        textos.push(t);
        var hueco = document.createElement("span");
        hueco.className = "dg__hueco";
        hueco.dataset.ok = t;
        // El ancho del hueco lo fija el rótulo más largo del diagrama, no
        // el suyo: si cada hueco midiera lo que su propia palabra, el
        // largo de la caja sería la respuesta.
        r.textContent = "";
        r.appendChild(hueco);
        huecos.push(hueco);

        hueco.addEventListener("click", function (e) {
          var dentro = hueco.querySelector(".dg__ficha");
          if (dentro && !elegida) { devolver(dentro); return; }
          if (elegida) poner(hueco, elegida);
          e.stopPropagation();
        });
        hueco.addEventListener("dragover", function (e) { e.preventDefault(); });
        hueco.addEventListener("drop", function (e) {
          e.preventDefault();
          if (elegida) poner(hueco, elegida);
        });
      });

      mezclar(textos.slice()).forEach(function (t) {
        var f = document.createElement("button");
        f.type = "button";
        f.className = "dg__ficha";
        f.textContent = t;
        f.draggable = true;
        f.addEventListener("click", function (e) {
          e.stopPropagation();
          if (f.closest(".dg__hueco")) { devolver(f); return; }
          elegir(f);
        });
        f.addEventListener("dragstart", function () { elegida = f; });
        bandeja.appendChild(f);
      });

      pie = document.createElement("div");
      pie.className = "dg__pie";
      pie.innerHTML =
        '<p class="dg__ayuda">Tocá un rótulo y después el lugar donde va. ' +
        'En la compu también se puede arrastrar.</p>' +
        '<p class="dg__faltan"></p>' +
        '<button type="button" class="dg__corregir">Corregir</button>' +
        '<p class="dg__marca"></p>';

      fig.appendChild(bandeja);
      fig.appendChild(pie);
      pie.querySelector(".dg__corregir").addEventListener("click", corregir);
      revisarCompleto();
      bandeja.scrollIntoView({ block: "nearest", behavior: "smooth" });
    }

    function salir() {
      armando = false;
      fig.classList.remove("dg--armando");
      boton.textContent = "Armá el diagrama";
      huecos.forEach(function (h) {
        var r = h.parentNode;
        r.textContent = h.dataset.ok;
      });
      huecos = [];
      if (bandeja) bandeja.remove();
      if (pie) pie.remove();
      bandeja = pie = elegida = null;
    }

    boton.addEventListener("click", function () {
      if (armando) salir(); else entrar();
    });
  }

  function iniciar() {
    [].slice.call(document.querySelectorAll(".dg")).forEach(montar);
  }

  // Va después de diagramas.js: necesita la barra .dg__ctrl que aquél crea.
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", iniciar);
  } else {
    iniciar();
  }
})();
