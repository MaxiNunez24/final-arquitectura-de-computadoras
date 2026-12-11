/* ------------------------------------------------------------------
   La pila: PUSH, POP, el intercambio y el CALL.

   REGLA NÚMERO UNO. Todo sale de `Teorías/Arq Clase1 Repaso OC.pdf`:

   · fil. 78 — apilar y desapilar son SIEMPRE dos acciones secuenciales:
               (1) movimiento de datos y (2) operación del puntero
               (Stack Pointer, SP), antes y/o después del movimiento.
   · fil. 79 — i80x86, PUSH: «1° decrementar SP, 2° guardar (apilar) el
               dato».
   · fil. 80 — i80x86, POP: «1° extraer (desapilar) el dato,
               2° incrementar el SP».
   · fil. 82 — M68xxx, POP: «1° incrementar el SP, 2° extraer el dato».
               Y: «los datos se van almacenando en posiciones
               decrecientes de memoria», o sea la pila crece hacia
               direcciones más chicas en las dos familias.
   · fil. 84 — el ejemplo de assembly que intercambia AX y CX con
               PUSH AX / PUSH CX / POP AX / POP CX.
   · fil. 92 — «Cada vez que se ejecuta una instrucción de CALL, se
               guarda en la Pila el valor actual del PC. Cuando se
               ejecuta una instrucción RET, el PC se carga con» ese
               valor.

   LO QUE LA ANIMACIÓN HACE VISIBLE: que el intercambio de la fil. 84
   no es un truco, es LIFO. Lo último que entró es lo primero que sale,
   y por eso POP AX recibe lo que había puesto PUSH CX.
   ------------------------------------------------------------------ */

(function () {
  "use strict";
  if (!window.Motor) return;
  var M = window.Motor;
  var caja = M.caja, texto = M.texto, flecha = M.flecha;

  M.registrar("pila-subrutinas", function (d) {
    var angosta = d && d.nombre === "angosta";

    var W = angosta ? 900 : 1700;
    var cx = W / 2;
    var xPila = angosta ? 300 : cx - 170;    // columna de celdas
    var AC = angosta ? 300 : 360;            // ancho de celda
    var HC = angosta ? 64 : 72;              // alto de celda
    var dyC = angosta ? 70 : 80;
    var yTope = angosta ? 400 : 420;         // celda de arriba (dir. más baja)
    var N = 4;                               // celdas visibles

    var piezas = {
      cartel: caja({
        x: cx, y: angosta ? 190 : 200, ancho: angosta ? 840 : 1240,
        alto: angosta ? 86 : 94, radio: 14, texto: "", tamano: angosta ? 20 : 25,
        peso: 700, opacidad: 0, relleno: "superficie", color: "texto",
      }),
      // Ojo con estas dos: la y de una caja es su CENTRO, así que la
      // primera celda empieza en yTope - HC/2. Con -58/-38 el «crece
      // hacia direcciones más chicas» caía justo sobre el borde de
      // arriba de la celda 0 y se leía partido.
      rotulo: texto({
        x: xPila, y: yTope - (angosta ? 94 : 104), texto: "LA PILA",
        tamano: angosta ? 20 : 24, peso: 800, color: "suave",
      }),
      crece: texto({
        x: xPila, y: yTope - (angosta ? 64 : 72),
        texto: "crece hacia direcciones MÁS CHICAS",
        tamano: angosta ? 14 : 17, color: "suave",
      }),
      // Los dos registros del ejemplo de la fil. 84.
      ax: caja({
        x: angosta ? 700 : cx + 420, y: angosta ? 400 : 420,
        ancho: angosta ? 230 : 280, alto: angosta ? 66 : 76, radio: 10,
        texto: "AX", tamano: angosta ? 20 : 24, peso: 700, opacidad: 0,
        relleno: "acento", color: "fondo",
      }),
      cxr: caja({
        x: angosta ? 700 : cx + 420, y: angosta ? 486 : 516,
        ancho: angosta ? 230 : 280, alto: angosta ? 66 : 76, radio: 10,
        texto: "CX", tamano: angosta ? 20 : 24, peso: 700, opacidad: 0,
        relleno: "acento2", color: "fondo",
      }),
      sp: caja({
        x: angosta ? 90 : cx - 500, y: yTope, ancho: angosta ? 130 : 170,
        alto: angosta ? 54 : 62, radio: 8, texto: "SP", tamano: angosta ? 19 : 23,
        peso: 800, opacidad: 0, relleno: "alerta", color: "fondo",
      }),
      paso: texto({
        x: cx, y: angosta ? 740 : 790, texto: "", tamano: angosta ? 20 : 25,
        peso: 700, color: "alerta", opacidad: 0, anchoMax: angosta ? 840 : 1400,
      }),
      nota: texto({
        x: cx, y: angosta ? 800 : 850, texto: "", tamano: angosta ? 19 : 23,
        color: "acento", peso: 600, opacidad: 0, anchoMax: angosta ? 840 : 1450,
      }),
      fuente: texto({
        x: cx, y: angosta ? 880 : 930,
        texto: "Teorías/Arq Clase1 Repaso OC.pdf, fil. 78–84 y 92",
        tamano: 16, color: "suave",
      }),
    };

    for (var i = 0; i < N; i++) {
      piezas["c" + i] = caja({
        x: xPila, y: yTope + i * dyC, ancho: AC, alto: HC, radio: 8,
        texto: "", tamano: angosta ? 19 : 23, peso: 700,
        relleno: "superficie", color: "texto", borde: "suave", grosorBorde: 2,
      });
    }

    // Mover el SP a la celda i, con el cartelito del paso.
    function spA(i, dur) {
      return { pieza: "sp", a: { y: yTope + i * dyC }, dur: dur || 0.5 };
    }

    return {
      titulo: "La pila: PUSH, POP y el intercambio",
      ancho: W,
      alto: angosta ? 940 : 990,
      piezas: piezas,
      linea: [
        { capitulo: "Dos acciones, siempre" },
        { subtitulo: "Apilar y desapilar requieren siempre dos acciones que se ejecutan secuencialmente: un movimiento de datos y una operación del puntero de pila, el ese pe." },
        { pieza: "cartel", a: { opacidad: 1, texto: "1 — Movimiento de datos\n2 — Operación del puntero (SP), antes y/o después del movimiento" }, dur: 0.5 },
        { pieza: "sp", a: { opacidad: 1 }, dur: 0.4 },
        { espera: "subtitulo" },
        { subtitulo: "Y el orden de esas dos acciones NO es el mismo en todos los procesadores. Ésa es la pregunta que se toma." },
        { espera: "subtitulo" },

        { capitulo: "PUSH en un i80x86" },
        { pieza: "cartel", a: { texto: "i80x86 · PUSH:   1° decrementar SP   →   2° apilar el dato", relleno: "acento", color: "fondo" }, dur: 0.4 },
        { pieza: "ax", a: { opacidad: 1, texto: "AX = 3355h" }, dur: 0.3 },
        { pieza: "cxr", a: { opacidad: 1, texto: "CX = 2244h" }, en: "<", dur: 0.3 },
        { subtitulo: "En un Intel, el PUSH primero decrementa el ese pe y después guarda el dato. Primero se hace lugar, después se escribe." },
        { pieza: "paso", a: { opacidad: 1, texto: "PUSH AX   ·   1° decrementar SP" }, dur: 0.3 },
        { pieza: "sp", a: { y: yTope + 2 * dyC }, dur: 0.01 },
        spA(1, 0.6),
        { pieza: "paso", a: { texto: "PUSH AX   ·   2° apilar el dato" }, dur: 0.3 },
        { pieza: "c1", a: { texto: "3355h", relleno: "acento", color: "fondo" }, dur: 0.4 },
        { espera: "subtitulo" },

        { subtitulo: "Ahora el segundo: PUSH CX. Otra vez, primero baja el ese pe y después escribe." },
        { pieza: "paso", a: { texto: "PUSH CX   ·   1° decrementar SP" }, dur: 0.3 },
        spA(0, 0.6),
        { pieza: "paso", a: { texto: "PUSH CX   ·   2° apilar el dato" }, dur: 0.3 },
        { pieza: "c0", a: { texto: "2244h", relleno: "acento2", color: "fondo" }, dur: 0.4 },
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "El SP apunta siempre al tope, y el tope está en la dirección MÁS CHICA." } },
        { espera: "subtitulo" },

        { capitulo: "POP, y el intercambio" },
        { pieza: "nota", a: { opacidad: 0 }, dur: 0.2 },
        { pieza: "cartel", a: { texto: "i80x86 · POP:   1° extraer el dato   →   2° incrementar SP", relleno: "exito", color: "fondo" }, dur: 0.4 },
        { subtitulo: "El POP es al revés: primero extrae el dato y después incrementa el ese pe. Y acá viene lo que hace el ejemplo de la clase." },
        { espera: "subtitulo" },

        { subtitulo: "La instrucción que sigue es POP AX. Mirá bien qué valor se lleva." },
        { espera: "subtitulo" },
        { marca: "pregunta", datos: {
          pregunta: "Después de PUSH AX y PUSH CX, ¿qué valor se lleva el POP AX?",
          opciones: ["El de AX, 3355h", "El de CX, 2244h"],
          correcta: 1,
          explicacion: "La pila es LIFO: lo último que entró es lo primero que sale. El último PUSH fue el de CX, así que el SP apunta a 2244h y eso es lo que se lleva el POP AX. Por eso la secuencia PUSH AX / PUSH CX / POP AX / POP CX INTERCAMBIA los dos registros.",
        } },
        { pieza: "paso", a: { opacidad: 1, texto: "POP AX   ·   1° extraer el dato" }, dur: 0.3 },
        { pieza: "ax", a: { texto: "AX = 2244h", relleno: "acento2" }, dur: 0.5 },
        { pieza: "c0", a: { texto: "", relleno: "superficie", color: "texto" }, dur: 0.3 },
        { pieza: "paso", a: { texto: "POP AX   ·   2° incrementar SP" }, dur: 0.3 },
        spA(1, 0.6),
        { subtitulo: "POP AX se lleva el dos mil doscientos cuarenta y cuatro, que lo había puesto el PUSH de CX." },
        { espera: "subtitulo" },

        { pieza: "paso", a: { texto: "POP CX   ·   1° extraer el dato" }, dur: 0.3 },
        { pieza: "cxr", a: { texto: "CX = 3355h", relleno: "acento" }, dur: 0.5 },
        { pieza: "c1", a: { texto: "", relleno: "superficie", color: "texto" }, dur: 0.3 },
        { pieza: "paso", a: { texto: "POP CX   ·   2° incrementar SP" }, dur: 0.3 },
        spA(2, 0.6),
        { pieza: "cartel", a: { texto: "AX y CX quedaron INTERCAMBIADOS, y la pila volvió a estar vacía.", relleno: "exito", color: "fondo" }, dur: 0.5 },
        { subtitulo: "Los dos registros quedaron intercambiados y la pila volvió a quedar como estaba. Eso es LIFO: lo último que entra es lo primero que sale." },
        { espera: "subtitulo" },

        { capitulo: "Intel contra Motorola" },
        { pieza: "paso", a: { opacidad: 0 }, dur: 0.2 },
        { pieza: "cartel", a: { texto: "i80x86 · POP:   1° extraer   →   2° incrementar SP\nM68xxx · POP:   1° incrementar SP   →   2° extraer", relleno: "alerta", color: "fondo" }, dur: 0.5 },
        { subtitulo: "Algunos procesadores la administran distinto. En la familia Motorola, el POP primero incrementa el ese pe y después extrae el dato: el orden es el opuesto al de Intel." },
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "En las dos familias la pila crece hacia direcciones decrecientes. Lo que cambia es CUÁNDO se toca el SP." } },
        { subtitulo: "Pero en las dos familias los datos se almacenan en posiciones decrecientes de memoria. Lo único que cambia es cuándo se toca el ese pe." },
        { espera: "subtitulo" },

        { capitulo: "Y el CALL usa lo mismo" },
        { pieza: "nota", a: { opacidad: 0 }, dur: 0.2 },
        { pieza: "cartel", a: { texto: "CALL:  se guarda en la pila el valor actual del PC\nRET:   el PC se carga con ese valor", relleno: "acento2", color: "fondo" }, dur: 0.5 },
        { pieza: "ax", a: { opacidad: 0 }, en: "<", dur: 0.3 },
        { pieza: "cxr", a: { opacidad: 0 }, en: "<", dur: 0.3 },
        { subtitulo: "Y todo esto no es sólo para guardar datos. Cada vez que se ejecuta un CALL se guarda en la pila el valor actual del pe ce, para poder volver." },
        { pieza: "paso", a: { opacidad: 1, texto: "CALL SUB1   ·   se apila el PC" }, dur: 0.3 },
        spA(1, 0.5),
        { pieza: "c1", a: { texto: "PC de vuelta", relleno: "acento2", color: "fondo" }, dur: 0.4 },
        { espera: "subtitulo" },
        { pieza: "paso", a: { texto: "RET   ·   el PC se carga con lo desapilado" }, dur: 0.3 },
        { pieza: "c1", a: { texto: "", relleno: "superficie", color: "texto" }, dur: 0.4 },
        spA(2, 0.5),
        { subtitulo: "Cuando se ejecuta el RET, el pe ce se carga con ese valor y el programa sigue en la instrucción siguiente al CALL. Por eso las subrutinas se pueden anidar: cada una deja su dirección de vuelta apilada." },
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "La pila es lo que hace posible anidar subrutinas: cada CALL deja su dirección de vuelta." } },
        { espera: "subtitulo" },
      ],
    };
  });
})();
