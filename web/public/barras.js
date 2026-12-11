/* ------------------------------------------------------------------
   Barras laterales redimensionables.

   Portado del sitio de Pensamiento Computacional (public/sidebars-resizable.js),
   con los nombres de este proyecto: prefijo `ac-` y clave `ac.barras`.

   Se arrastra una manija sobre el borde interno de cada barra: la de
   navegación (izquierda) y el índice de la página (derecha).
     · arrastrar      → ajusta el ancho
     · doble clic     → esconde / muestra esa barra
     · ←/→ (enfocada) → ajuste fino; con Shift, paso grande
     · botón ↺        → vuelve al ancho por defecto

   Se recuerda por navegador en localStorage. Si el navegador no deja
   guardar (modo privado), la sesión sigue funcionando igual: sólo no se
   recuerda.

   NO toca el DOM de Starlight salvo para agregar las dos manijas al
   <body>: mueve dos variables CSS que astro.css enlaza con las de
   Starlight (--ac-izq-w y --ac-der-w).

   En el celular Starlight no muestra las barras como columnas fijas, así
   que las manijas quedan ocultas por media query. El sitio se lee
   principalmente desde el celular: esto es de escritorio y no puede
   estorbar ahí.
   ------------------------------------------------------------------ */

(function () {
  "use strict";

  var raiz = document.documentElement;
  var CLAVE = "ac.barras";

  // Límites del arrastre. El mínimo no es 0 a propósito: a 0 la barra
  // quedaría inusable sin forma de saber que sigue ahí. Para esconderla
  // del todo está el doble clic.
  var MIN_I = 150, MAX_I = 520;
  var MIN_D = 150, MAX_D = 460;

  // Los defaults del CSS. Se usan al restaurar tras un doble clic si no
  // había ancho previo guardado.
  var DEF_I = 256, DEF_D = 352;

  function px(v) { return v + "px"; }
  function acotar(v, a, b) { return Math.max(a, Math.min(b, v)); }

  function leer() {
    try { return JSON.parse(localStorage.getItem(CLAVE) || "{}") || {}; }
    catch (e) { return {}; }
  }
  function guardar() {
    try { localStorage.setItem(CLAVE, JSON.stringify(estado)); }
    catch (e) { /* modo privado: sin persistencia, pero todo lo demás anda */ }
  }

  var estado = leer();

  // Aplicar lo guardado cuanto antes, para que no se vea el salto desde
  // el ancho por defecto.
  if (typeof estado.izq === "number") raiz.style.setProperty("--ac-izq-w", px(estado.izq));
  if (typeof estado.der === "number") raiz.style.setProperty("--ac-der-w", px(estado.der));

  function elIzq() { return document.querySelector(".sidebar-pane"); }
  function elDer() { return document.querySelector(".right-sidebar-container"); }

  function anchoIzq() {
    var e = elIzq();
    return e ? Math.round(e.getBoundingClientRect().width) : DEF_I;
  }
  function anchoDer() {
    var e = elDer();
    return e ? Math.round(e.getBoundingClientRect().width) : DEF_D;
  }
  function ponerIzq(w) { raiz.style.setProperty("--ac-izq-w", px(w)); }
  function ponerDer(w) { raiz.style.setProperty("--ac-der-w", px(w)); }

  function crearManija(lado) {
    var m = document.createElement("div");
    m.className = "ac-manija ac-manija--" + lado;
    m.setAttribute("role", "separator");
    m.setAttribute("aria-orientation", "vertical");
    m.setAttribute("aria-label",
      "Ancho de la barra " + (lado === "izq" ? "de navegación" : "del índice"));
    m.tabIndex = 0;
    m.title = "Arrastrá para ajustar el ancho · doble clic para esconder o mostrar";

    // Botón de reset. Aparece al pasar el cursor, y queda fijo si esa
    // barra fue modificada (así se ve que hay algo que restablecer).
    var b = document.createElement("button");
    b.type = "button";
    b.className = "ac-reset";
    b.textContent = "↺";
    b.title = "Restablecer el ancho por defecto";
    b.setAttribute("aria-label",
      "Restablecer el ancho de la barra " + (lado === "izq" ? "de navegación" : "del índice"));
    // Que tocar el botón no arranque un arrastre.
    b.addEventListener("pointerdown", function (e) { e.stopPropagation(); });
    b.addEventListener("click", function (e) { e.stopPropagation(); restablecer(lado); });

    m.appendChild(b);
    document.body.appendChild(m);
    return m;
  }

  var mI = crearManija("izq");
  var mD = crearManija("der");

  // Marca cada manija como modificada (muestra el ↺ de forma persistente).
  function marcas() {
    mI.classList.toggle("es-propio", typeof estado.izq === "number");
    mD.classList.toggle("es-propio", typeof estado.der === "number");
  }

  function restablecer(lado) {
    if (lado === "izq") {
      raiz.style.removeProperty("--ac-izq-w");
      delete estado.izq;
      delete estado.izqPrev;
    } else {
      raiz.style.removeProperty("--ac-der-w");
      delete estado.der;
      delete estado.derPrev;
    }
    guardar();
    marcas();
    ubicar();
  }

  function bordeCabecera() {
    var h = document.querySelector("header.header") || document.querySelector(".header");
    return h ? Math.max(0, h.getBoundingClientRect().bottom) : 0;
  }

  // Pone cada manija sobre el borde interno de su barra.
  function ubicar() {
    var arriba = bordeCabecera();
    var alto = window.innerHeight - arriba;

    var i = elIzq();
    if (i) {
      var ri = i.getBoundingClientRect();
      mI.style.top = px(arriba);
      mI.style.height = px(alto);
      mI.style.left = px(ri.right - 5);
      mI.style.display = "";
    } else {
      mI.style.display = "none";
    }

    var d = elDer();
    if (d) {
      var rd = d.getBoundingClientRect();
      mD.style.top = px(arriba);
      mD.style.height = px(alto);
      mD.style.left = px(rd.left - 5);
      mD.style.display = "";
    } else {
      // Páginas sin índice a la derecha (la portada, por ejemplo).
      mD.style.display = "none";
    }
  }

  function arrastrar(lado, ev) {
    ev.preventDefault();
    var manija = lado === "izq" ? mI : mD;
    manija.classList.add("se-arrastra");
    document.body.classList.add("ac-arrastrando");

    // Se ancla el borde FIJO de la barra al empezar: así el ancho sale de
    // la posición del puntero y el arrastre va 1:1 con el mouse.
    var ancla = lado === "izq"
      ? elIzq().getBoundingClientRect().left
      : elDer().getBoundingClientRect().right;

    function mover(e) {
      if (lado === "izq") ponerIzq(acotar(e.clientX - ancla, MIN_I, MAX_I));
      else ponerDer(acotar(ancla - e.clientX, MIN_D, MAX_D));
      ubicar();
    }
    function soltar() {
      document.removeEventListener("pointermove", mover);
      document.removeEventListener("pointerup", soltar);
      manija.classList.remove("se-arrastra");
      document.body.classList.remove("ac-arrastrando");
      // Se guarda SÓLO el lado que se movió: si no, el otro quedaría
      // marcado como modificado sin haberlo tocado.
      if (lado === "izq") estado.izq = anchoIzq();
      else estado.der = anchoDer();
      guardar();
      marcas();
      ubicar();
    }
    document.addEventListener("pointermove", mover);
    document.addEventListener("pointerup", soltar);
  }

  // Doble clic: esconder (ancho 0) o volver al último ancho.
  function alternar(lado) {
    if (lado === "izq") {
      if (anchoIzq() > 8) {
        estado.izqPrev = anchoIzq();
        estado.izq = 0;
      } else {
        estado.izq = estado.izqPrev || DEF_I;
      }
      ponerIzq(estado.izq);
    } else {
      if (anchoDer() > 8) {
        estado.derPrev = anchoDer();
        estado.der = 0;
      } else {
        estado.der = estado.derPrev || DEF_D;
      }
      ponerDer(estado.der);
    }
    guardar();
    marcas();
    ubicar();
  }

  // Teclado: ←/→ ajustan; con Shift, paso grande.
  function tecla(lado, e) {
    if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
    e.preventDefault();
    var paso = (e.shiftKey ? 32 : 12) * (e.key === "ArrowRight" ? 1 : -1);
    if (lado === "izq") {
      estado.izq = acotar(anchoIzq() + paso, MIN_I, MAX_I);
      ponerIzq(estado.izq);
    } else {
      // La manija derecha está en el borde IZQUIERDO de su barra: → la achica.
      estado.der = acotar(anchoDer() - paso, MIN_D, MAX_D);
      ponerDer(estado.der);
    }
    guardar();
    marcas();
    ubicar();
  }

  mI.addEventListener("pointerdown", function (e) { arrastrar("izq", e); });
  mD.addEventListener("pointerdown", function (e) { arrastrar("der", e); });
  mI.addEventListener("dblclick", function () { alternar("izq"); });
  mD.addEventListener("dblclick", function () { alternar("der"); });
  mI.addEventListener("keydown", function (e) { tecla("izq", e); });
  mD.addEventListener("keydown", function (e) { tecla("der", e); });

  window.addEventListener("resize", ubicar);
  window.addEventListener("scroll", ubicar, { passive: true });

  // El índice de la derecha termina de tomar su ancho DESPUÉS de que corre
  // este script: hasta entonces mide 0 y su borde izquierdo coincide con el
  // de la navegación, así que las dos manijas quedaban una encima de la otra
  // y parecía que la derecha no existía. Con temporizadores fijos no alcanza
  // —el momento en que se asienta depende de la máquina—, así que se observa
  // el tamaño real de las dos barras y se reubica cuando cambie.
  function observar() {
    if (typeof ResizeObserver !== "function") return;
    var obs = new ResizeObserver(ubicar);
    [elIzq(), elDer(), document.querySelector("header.header")].forEach(function (e) {
      if (e) obs.observe(e);
    });
  }

  marcas();
  if (document.readyState !== "loading") { ubicar(); observar(); }
  else document.addEventListener("DOMContentLoaded", function () { ubicar(); observar(); });
  // Red de seguridad por si el navegador no trae ResizeObserver.
  setTimeout(ubicar, 300);
  setTimeout(ubicar, 1200);
})();
