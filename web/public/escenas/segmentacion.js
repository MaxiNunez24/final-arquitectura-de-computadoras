/* ------------------------------------------------------------------
   Segmentación — el cauce de 5 etapas, el throughput y el forwarding.

   REGLA NÚMERO UNO. Lo que se anima:

   · Las 5 fases F-D-X-M-W y qué instrucciones usan cada una
     (`Teorías/04 Arq clase4 Segmentación de cauce.pdf`, fil. 45–54).
   · El ejemplo de forwarding LW → SW, con su cronograma textual
     (`Teorías/05 Arq clase5 Algunas soluciones.pdf`, fil. 12–27):

         LW R1, 100(R2)    F  D  X  M  W
         SW R1, 0(R10)        F  D  X  M  W

     y el adelantamiento desde la salida de M de LW a la entrada de M
     de SW.

   LO QUE NO SE ANIMA, A PROPÓSITO: los ciclos de parada del ejemplo
   LW → ADD. Las filminas se contradicen —la clase 4 dice que se retrasa
   la D del ADD 3 ciclos y la clase 5 dice que con 2 ciclos de parada
   alcanza, las dos con la misma justificación del medio ciclo—. Animar
   un número sería elegir por la cátedra. Queda explicado en la ficha
   con su aviso.
   ------------------------------------------------------------------ */

(function () {
  "use strict";
  if (!window.Motor) return;
  var M = window.Motor;
  var caja = M.caja, texto = M.texto, flecha = M.flecha;

  var ETAPAS = ["F", "D", "X", "M", "W"];

  M.registrar("cauce-nanomips", function (d) {
    var angosta = d && d.nombre === "angosta";
    var W = angosta ? 108 : 132;   // ancho de cada celda
    var H = angosta ? 70 : 84;
    var x0 = angosta ? 300 : 430;  // centro de la primera celda
    var y0 = angosta ? 300 : 320;
    var dy = angosta ? 110 : 130;

    var piezas = {
      rotCiclos: texto({ x: angosta ? 450 : 900, y: y0 - 110,
                         texto: "ciclos de reloj  →", tamano: 22, color: "suave" }),
    };

    // Encabezado de ciclos.
    for (var c = 0; c < 8; c++) {
      piezas["c" + c] = texto({ x: x0 + c * W, y: y0 - 60, texto: String(c + 1),
                                tamano: 20, color: "suave" });
    }

    // Dos instrucciones, con sus 5 etapas cada una. Arrancan invisibles.
    [0, 1].forEach(function (i) {
      piezas["rot" + i] = texto({
        x: angosta ? 450 : 190, y: angosta ? y0 + i * dy - 46 : y0 + i * dy,
        texto: i === 0 ? "LW R1, 100(R2)" : "SW R1, 0(R10)",
        tamano: angosta ? 21 : 23, peso: 600, fuente: "mono",
        alineacion: angosta ? "centro" : "fin",
      });
      ETAPAS.forEach(function (e, k) {
        // La instrucción i entra i ciclos después: eso ES el solapamiento.
        // La SW arranca en el ciclo 2, como en el cronograma de la filmina.
        piezas["e" + i + k] = caja({
          x: x0 + (k + i) * W, y: y0 + i * dy, ancho: W - 12, alto: H, radio: 8,
          texto: e, tamano: 26, peso: 700, opacidad: 0,
          relleno: i === 0 ? "acento" : "acento2", color: "fondo",
        });
      });
    });

    piezas.fwd = flecha({
      desde: { pieza: "e03", lado: "abajo" },
      hasta: { pieza: "e13", lado: "arriba" },
      progreso: 0, grosor: 6, color: "exito",
      etiqueta: "adelantamiento", tamanoEtiqueta: 20,
    });

    piezas.nota = texto({
      x: angosta ? 450 : 900, y: angosta ? 780 : 640, texto: "", tamano: 26,
      color: "acento", peso: 600, opacidad: 0, anchoMax: angosta ? 820 : 1400,
    });
    piezas.fuente = texto({
      x: angosta ? 450 : 900, y: angosta ? 850 : 700,
      texto: "Teorías/04 Arq clase4, fil. 45–54 · Teorías/05 Arq clase5, fil. 12–27",
      tamano: 17, color: "suave",
    });

    var linea = [
      { capitulo: "Las 5 etapas" },
      { subtitulo: "Toda instrucción pasa por las mismas 5 fases: Búsqueda, Decodificación, Ejecución, Memoria y Escritura." },
    ];
    ETAPAS.forEach(function (_, k) {
      linea.push({ pieza: "e0" + k, a: { opacidad: 1 }, dur: 0.35, en: k ? "<0.25" : undefined });
    });
    linea.push({ espera: "subtitulo" });

    linea = linea.concat([
      { capitulo: "Una instrucción NO va más rápido" },
      { subtitulo: "La LW tarda sus 5 ciclos igual que antes. La segmentación no acelera una instrucción: lo que mejora es cuántas terminan por unidad de tiempo." },
      { espera: "subtitulo" },

      { capitulo: "La segunda entra enseguida" },
    ]);
    ETAPAS.forEach(function (_, k) {
      linea.push({ pieza: "e1" + k, a: { opacidad: 1 }, dur: 0.35, en: k ? "<0.25" : undefined });
    });
    linea = linea.concat([
      { subtitulo: "La SW arranca en el ciclo 2, apenas la LW libera la unidad de búsqueda. Ése es el throughput." },
      { espera: "subtitulo" },
      { pieza: "nota", a: { opacidad: 1, texto: "Si no te queda otra que escribir una sola frase: la segmentación NO acelera cada instrucción, mejora el throughput." } },
      { espera: "subtitulo" },

      { marca: "pregunta", datos: {
        pregunta: "Con el cauce lleno, ¿qué mejora respecto de no segmentar?",
        opciones: [
          "Cada instrucción tarda menos ciclos",
          "Terminan más instrucciones por unidad de tiempo",
          "Se usan menos registros",
        ],
        correcta: 1,
        explicacion: "Cada instrucción sigue tardando sus 5 etapas. Lo que cambia es que hay varias en vuelo a la vez, así que terminan más por unidad de tiempo.",
      } },

      { pieza: "nota", a: { opacidad: 0 }, dur: 0.4 },

      { capitulo: "El conflicto: RAW" },
      { pieza: "e03", a: { resaltado: 1 }, dur: 0.5 },
      { pieza: "e13", a: { resaltado: 1 }, en: "<", dur: 0.5 },
      { subtitulo: "Las dos usan R1. La SW lo necesita en su etapa M, pero la LW recién lo escribe en el registro en su etapa W, que viene después." },
      { espera: "subtitulo" },
      { pieza: "nota", a: { opacidad: 1, texto: "No se puede ejecutar el ciclo M de SW hasta que se resuelva el ciclo W de LW." } },
      { espera: "subtitulo" },

      { capitulo: "La solución: forwarding" },
      { subtitulo: "Pero el dato YA está disponible a la salida de la etapa M de la LW, aunque todavía no se haya cargado en R1." },
      { espera: "subtitulo" },
      { pieza: "fwd", a: { progreso: 1 }, dur: 1.1 },
      { pieza: "nota", a: { opacidad: 1, texto: "Un camino que lo adelante desde la salida de M hasta la entrada de M evita tener que esperar la W." } },
      { espera: "subtitulo" },

      { marca: "pregunta", datos: {
        pregunta: "¿De dónde sale el dato que se adelanta?",
        opciones: [
          "Del registro R1, que ya fue escrito",
          "De la salida de la etapa M de la LW, antes de escribirse en R1",
          "De la memoria, que se vuelve a leer",
        ],
        correcta: 1,
        explicacion: "Ése es el punto del forwarding: el dato existe a la salida de M aunque R1 todavía no se haya escrito. Por eso no hay que esperar la W.",
      } },
    ]);

    return {
      titulo: "El cauce de 5 etapas y el adelantamiento",
      ancho: angosta ? 900 : 1800,
      alto: angosta ? 950 : 780,
      piezas: piezas,
      linea: linea,
    };
  });
})();
