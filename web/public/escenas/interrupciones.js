/* ------------------------------------------------------------------
   Interrupciones — el PIC y su diálogo con la CPU.

   REGLA NÚMERO UNO: todo sale de `Teorías/02 Arq clase2 Interrupciones.pdf`,
   fil. 32–36 (el diálogo PIC↔CPU) y fil. 43 (los registros internos).

   Los 4 pasos del diálogo son los de la filmina, en su orden:
     1. El PIC recibe los pedidos de los periféricos.
     2. El PIC pide atención a la CPU con IntR.
     3. La CPU avisa que está lista con IntA.
     4. El PIC pone el vector en el bus de datos; la CPU lo lee y busca en
        memoria el servicio correspondiente.

   Los registros y lo que hace cada uno también son textuales:
     IRR  contiene los PEDIDOS de los periféricos. Indica con bit en 1.
     IMR  habilita/deshabilita los pedidos. ENMASCARA CON 1.
     ISR  identifica la interrupción EN SERVICIO. Indica con bit en 1.
     INT0…INT7  el vector de cada interrupción.

   Los bits que se muestran son los del ejercicio de la tecla F10 del anexo,
   que el sitio ya documenta: IMR en FEh deja pasar sólo la INT0.
   ------------------------------------------------------------------ */

(function () {
  "use strict";
  if (!window.Motor) return;
  var M = window.Motor;
  var caja = M.caja, texto = M.texto, flecha = M.flecha;

  M.registrar("pic-dialogo", function (d) {
    var angosta = d && d.nombre === "angosta";

    // En angosto todo se apila; en ancho, periféricos | PIC | CPU.
    var xPer = angosta ? 170 : 180;
    var yPer = angosta ? 230 : 300;
    var sepPer = angosta ? 120 : 160;
    var xPic = angosta ? 450 : 760;
    var yPic = angosta ? 900 : 480;
    var xCpu = angosta ? 450 : 1380;
    var yCpu = angosta ? 1560 : 380;

    var piezas = {
      // ---- Periféricos ----
      rotPer: texto({ x: xPer, y: yPer - 80, texto: "Periféricos", tamano: 26, peso: 700 }),
      p0: caja({ x: xPer, y: yPer, ancho: 230, alto: 80, radio: 10, texto: "teclado", tamano: 22 }),
      p1: caja({ x: xPer, y: yPer + sepPer, ancho: 230, alto: 80, radio: 10, texto: "timer", tamano: 22 }),
      p2: caja({ x: xPer, y: yPer + 2 * sepPer, ancho: 230, alto: 80, radio: 10, texto: "impresora", tamano: 22 }),

      // ---- El PIC: la caja grande va primero para quedar por debajo ----
      pic: caja({
        x: xPic, y: yPic, ancho: angosta ? 620 : 540, alto: 560, radio: 16,
        texto: "", relleno: "superficie", borde: "acento", grosorBorde: 4,
      }),
      rotPic: texto({ x: xPic, y: yPic - 240, texto: "PIC", tamano: 34, peso: 800, color: "acento" }),
      subPic: texto({ x: xPic, y: yPic - 205, texto: "Controlador Programable de Interrupciones",
                      tamano: 17, color: "suave", anchoMax: angosta ? 580 : 500 }),

      irr: caja({ x: xPic, y: yPic - 130, ancho: angosta ? 540 : 460, alto: 86, radio: 10,
                  texto: "IRR · 0000 0000", tamano: 24, relleno: "fondo" }),
      imr: caja({ x: xPic, y: yPic - 20, ancho: angosta ? 540 : 460, alto: 86, radio: 10,
                  texto: "IMR · 0000 0000", tamano: 24, relleno: "fondo" }),
      isr: caja({ x: xPic, y: yPic + 90, ancho: angosta ? 540 : 460, alto: 86, radio: 10,
                  texto: "ISR · 0000 0000", tamano: 24, relleno: "fondo" }),
      vec: caja({ x: xPic, y: yPic + 200, ancho: angosta ? 540 : 460, alto: 86, radio: 10,
                  texto: "INT0…INT7 · el vector de cada una", tamano: 22, relleno: "fondo", color: "suave" }),

      // ---- CPU ----
      cpu: caja({ x: xCpu, y: yCpu, ancho: 280, alto: 180, radio: 14,
                  texto: "CPU", tamano: 32, peso: 700 }),
      tabla: caja({ x: xCpu, y: yCpu + 250, ancho: 280, alto: 150, radio: 10,
                    texto: "tabla de\nvectores", tamano: 22, color: "suave", opacidad: 0.35 }),

      // ---- Señales ----
      fPed: flecha({ desde: "p0", hasta: "irr", progreso: 0, grosor: 5, color: "acento",
                     etiqueta: "pedido", tamanoEtiqueta: 20 }),
      fIntR: flecha({ desde: { pieza: "pic", lado: angosta ? "abajo" : "derecha" },
                      hasta: { pieza: "cpu", lado: angosta ? "arriba" : "izquierda" },
                      progreso: 0, grosor: 6, color: "alerta",
                      etiqueta: "IntR", tamanoEtiqueta: 24, ladoEtiqueta: -1 }),
      fIntA: flecha({ desde: { pieza: "cpu", lado: angosta ? "arriba" : "izquierda", dy: 40 },
                      hasta: { pieza: "pic", lado: angosta ? "abajo" : "derecha", dy: 40 },
                      progreso: 0, grosor: 6, color: "exito",
                      etiqueta: "IntA", tamanoEtiqueta: 24 }),
      fVec: flecha({ desde: "vec", hasta: "tabla", progreso: 0, grosor: 5, color: "acento2",
                     etiqueta: "vector por el bus de datos", tamanoEtiqueta: 19, curvatura: -0.25 }),

      nota: texto({ x: angosta ? 450 : 780, y: angosta ? 1800 : 880, texto: "", tamano: 25,
                    color: "acento", peso: 600, opacidad: 0, anchoMax: angosta ? 820 : 1400 }),
      fuente: texto({ x: angosta ? 450 : 780, y: angosta ? 1870 : 930,
                      texto: "Teorías/02 Arq clase2 Interrupciones.pdf, fil. 32–36 y 43",
                      tamano: 17, color: "suave" }),
    };

    return {
      titulo: "El PIC y su diálogo con la CPU",
      ancho: angosta ? 900 : 1700,
      alto: angosta ? 1950 : 1000,
      piezas: piezas,
      linea: [
        { capitulo: "El escenario" },
        { subtitulo: "La CPU tiene UNA sola entrada de pedido de interrupción, y hay varios periféricos que piden atención. Alguien tiene que ordenar eso." },
        { espera: "subtitulo" },
        { pieza: "pic", a: { resaltado: 1 }, dur: 0.6 },
        { subtitulo: "Ése es el PIC: genera el vector, administra prioridades y habilita interrupciones." },
        { espera: "subtitulo" },
        { pieza: "pic", a: { resaltado: 0 }, dur: 0.4 },

        { capitulo: "1 · Llega el pedido" },
        { pieza: "fPed", a: { progreso: 1 }, dur: 0.9 },
        { pieza: "irr", a: { texto: "IRR · 0000 0001", relleno: "superficie", resaltado: 1 }, dur: 0.5 },
        { subtitulo: "El IRR contiene los pedidos de los periféricos, e indica con bit en 1. Acá pidió el de la INT0." },
        { espera: "subtitulo" },
        { pieza: "irr", a: { resaltado: 0 }, dur: 0.3 },

        { capitulo: "2 · El IMR decide si pasa" },
        { pieza: "imr", a: { texto: "IMR · 1111 1110   (FEh)", relleno: "superficie", resaltado: 1 }, dur: 0.6 },
        { subtitulo: "El IMR enmascara CON 1. Este valor —FEh— tiene el bit 0 en cero: deja pasar sólo la INT0 y tapa las otras siete." },
        { espera: "subtitulo" },

        { marca: "pregunta", datos: {
          pregunta: "El IMR enmascara con 1. Si quisieras tapar TODAS las interrupciones, ¿qué cargarías?",
          opciones: ["00h", "FFh", "FEh"],
          correcta: 1,
          explicacion: "FFh pone los 8 bits en 1, y como enmascara con 1, quedan las 8 tapadas. FEh es el del ejemplo: tapa 7 y deja pasar la INT0.",
        } },

        { pieza: "imr", a: { resaltado: 0 }, dur: 0.3 },

        { capitulo: "3 · IntR y IntA" },
        { pieza: "fIntR", a: { progreso: 1 }, dur: 0.9 },
        { subtitulo: "El PIC le pide atención a la CPU con la señal IntR." },
        { espera: "subtitulo" },
        { pieza: "fIntA", a: { progreso: 1 }, dur: 0.9 },
        { subtitulo: "Cuando la CPU está lista, contesta con IntA. Recién entonces el PIC puede hablar." },
        { espera: "subtitulo" },

        { marca: "pregunta", datos: {
          pregunta: "¿En qué orden ocurren?",
          opciones: ["Primero IntR, después IntA", "Primero IntA, después IntR", "Las dos a la vez"],
          correcta: 0,
          explicacion: "La CPU no reconoce algo que todavía no le pidieron. Primero el PIC pide (IntR) y después la CPU reconoce (IntA).",
        } },

        { capitulo: "4 · El vector" },
        { pieza: "isr", a: { texto: "ISR · 0000 0001", relleno: "superficie", resaltado: 1 }, dur: 0.5 },
        { subtitulo: "El ISR marca cuál está EN SERVICIO. Ojo: el IRR guarda los pedidos, el ISR lo que ya se está atendiendo." },
        { espera: "subtitulo" },
        { pieza: "fVec", a: { progreso: 1 }, dur: 1 },
        { pieza: "tabla", a: { opacidad: 1, resaltado: 1 }, dur: 0.5 },
        { subtitulo: "El PIC pone el número de interrupción en el bus de datos. La CPU lo lee y busca en memoria el vector del servicio." },
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "Como se hace por hardware, es mucho más rápido que preguntarle a cada periférico." } },
        { espera: "subtitulo" },
        { pieza: "isr", a: { resaltado: 0 }, dur: 0.3 },
        { pieza: "tabla", a: { resaltado: 0 }, en: "<" },
      ],
    };
  });
})();
