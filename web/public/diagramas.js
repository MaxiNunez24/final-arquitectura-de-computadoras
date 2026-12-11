/* ------------------------------------------------------------------
   Diagramas mnemotécnicos: el comportamiento.

   El HTML de cada diagrama lo genera scripts/gen_diagramas.py desde
   data/diagramas.yml y queda ESCRITO en la ficha, entre marcas. Este
   archivo no dibuja nada: sólo agrega el poder esconder y mostrar las
   descripciones, que es lo que lo vuelve material de repaso.

   Es mejora progresiva, igual que pestanas.js: sin JS el diagrama se ve
   completo —la forma la hace el CSS— y nada se pierde. Lo único que
   falta sin JS son los botones.

   Tres estados por diagrama:
     · abierto  — se ve todo (el default, y lo que se ve sin JS)
     · cerrado  — sólo los rótulos: el diagrama como autoevaluación
     · mixto    — el alumno abrió o cerró algunos a mano

   Se recuerda por diagrama en localStorage, con la clave `ac.diagramas`,
   porque la gracia del modo cerrado es volver a la misma ficha al otro
   día y que siga cerrado.
   ------------------------------------------------------------------ */

(function () {
  "use strict";

  var CLAVE = "ac.diagramas";

  function leer() {
    try { return JSON.parse(localStorage.getItem(CLAVE) || "{}") || {}; }
    catch (e) { return {}; }
  }

  var estado = leer();

  function guardar() {
    try { localStorage.setItem(CLAVE, JSON.stringify(estado)); }
    catch (e) { /* modo privado: la sesión anda, sólo no se recuerda */ }
  }

  function montar(fig) {
    if (fig.dataset.montado) return;

    // Cada nodo con descripción se vuelve un botón que la despliega.
    var nodos = [].slice.call(fig.querySelectorAll(".dg__n"));
    var plegables = [];

    nodos.forEach(function (nodo, i) {
      var cab = nodo.querySelector(":scope > .dg__cab");
      var det = nodo.querySelector(":scope > .dg__d");
      if (!cab || !det) return;

      var id = (fig.dataset.esquema || "dg") + "-d" + i;
      det.id = id;

      // La cabecera pasa a ser un botón de verdad: accesible con teclado y
      // anunciado como plegable. Se arma acá y no en el HTML generado para
      // que sin JS no haya un botón que no hace nada.
      var b = document.createElement("button");
      b.type = "button";
      b.className = "dg__boton";
      b.setAttribute("aria-controls", id);
      while (cab.firstChild) b.appendChild(cab.firstChild);

      var ch = document.createElement("span");
      ch.className = "dg__ch";
      ch.setAttribute("aria-hidden", "true");
      b.appendChild(ch);

      cab.appendChild(b);
      cab.classList.add("es-boton");

      var par = { nodo: nodo, boton: b, det: det };
      plegables.push(par);

      b.addEventListener("click", function () {
        poner(par, nodo.classList.contains("esta-cerrado"));
        // Tocar un nodo a mano deja el diagrama en mixto: los botones de
        // arriba dejan de mentir sobre el estado.
        estado[fig.dataset.esquema] = "mixto";
        guardar();
        pintarBotones();
      });
    });

    if (!plegables.length) {
      fig.dataset.montado = "1";
      return;
    }

    function poner(par, abrir) {
      par.nodo.classList.toggle("esta-cerrado", !abrir);
      par.boton.setAttribute("aria-expanded", abrir ? "true" : "false");
      par.det.hidden = !abrir;
    }

    function todos(abrir) {
      plegables.forEach(function (p) { poner(p, abrir); });
    }

    // Barra de control del diagrama.
    var ctrl = document.createElement("div");
    ctrl.className = "dg__ctrl";

    var bTodo = document.createElement("button");
    bTodo.type = "button";
    bTodo.className = "dg__ctrl-b";

    var bUno = document.createElement("button");
    bUno.type = "button";
    bUno.className = "dg__ctrl-b";
    bUno.textContent = "Mostrar uno al azar";
    bUno.title = "Abre una descripción cualquiera de las que están cerradas";

    function pintarBotones() {
      var cerrados = plegables.filter(function (p) {
        return p.nodo.classList.contains("esta-cerrado");
      }).length;
      var todoCerrado = cerrados === plegables.length;
      bTodo.textContent = todoCerrado
        ? "Mostrar las descripciones"
        : "Esconder las descripciones";
      bTodo.title = todoCerrado
        ? "Vuelve a mostrar las " + plegables.length + " descripciones"
        : "Deja sólo los rótulos, para probarte a vos mismo";
      bUno.hidden = cerrados === 0;
      ctrl.classList.toggle("es-estudio", todoCerrado);
    }

    bTodo.addEventListener("click", function () {
      var todoCerrado = plegables.every(function (p) {
        return p.nodo.classList.contains("esta-cerrado");
      });
      todos(todoCerrado);
      estado[fig.dataset.esquema] = todoCerrado ? "abierto" : "cerrado";
      guardar();
      pintarBotones();
    });

    bUno.addEventListener("click", function () {
      var cerrados = plegables.filter(function (p) {
        return p.nodo.classList.contains("esta-cerrado");
      });
      if (!cerrados.length) return;
      var p = cerrados[Math.floor(Math.random() * cerrados.length)];
      poner(p, true);
      p.nodo.scrollIntoView({ block: "nearest", behavior: "smooth" });
      estado[fig.dataset.esquema] = "mixto";
      guardar();
      pintarBotones();
    });

    ctrl.appendChild(bTodo);
    ctrl.appendChild(bUno);

    var cab = fig.querySelector(".dg__titulo");
    if (cab) cab.appendChild(ctrl);
    else fig.insertBefore(ctrl, fig.firstChild);

    // Estado inicial: lo que el alumno dejó la última vez; si nunca tocó
    // nada, lo que pida el diagrama (data-inicio), y si no, todo abierto.
    var guardado = estado[fig.dataset.esquema] || fig.dataset.inicio || "abierto";
    todos(guardado !== "cerrado");
    pintarBotones();

    fig.dataset.montado = "1";
  }

  function iniciar() {
    [].slice.call(document.querySelectorAll(".dg")).forEach(montar);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", iniciar);
  } else {
    iniciar();
  }
})();
