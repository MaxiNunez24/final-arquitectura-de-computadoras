/* ------------------------------------------------------------------
   Paralelismo — la taxonomía de Flynn, con las 4 estructuras funcionales.

   REGLA NÚMERO UNO. Todo sale de
   `Teorías/09 Arq clase9 Procesamiento paralelo.pdf`:

   · fil. 6  — las 4 categorías y de qué se clasifican.
   · fil. 7  — SISD: «UC — SI — EP — SD — UM», con las referencias
               textuales: UC unidad de control (captura de
               instrucciones), EP elemento de proceso (ejecuta),
               UM unidad de memoria (almacenamiento de datos),
               SI secuencia de instrucciones, SD secuencia de datos.
   · fil. 9  — SIMD: una UC, SI única, EP1..EPn, cada uno con su SD a
               su memoria local ML1..MLn.
   · fil. 12 — MISD: UC1..UCn, cada una con su SI a su EP, y UNA sola
               SD que los atraviesa hacia la UM.
   · fil. 14 — MISD es un modelo teórico: «no hay registros de máquinas
               de este tipo». La errata «tipo SIMD» donde dice MISD está
               marcada [sic] en la ficha; acá no se repite el error ni
               se corrige el original: simplemente no se cita esa frase.
   · fil. 15 — MIMD de memoria compartida: UC1..UCn, EP1..EPn y una
               memoria compartida.

   LA MNEMOTECNIA, que es lo que la animación hace visible: la primera
   letra dice cuántas SECUENCIAS DE INSTRUCCIONES (Single o Multiple) y
   la segunda cuántas SECUENCIAS DE DATOS. Nada más que eso.
   ------------------------------------------------------------------ */

(function () {
  "use strict";
  if (!window.Motor) return;
  var M = window.Motor;
  var caja = M.caja, texto = M.texto, flecha = M.flecha;

  M.registrar("flynn-taxonomia", function (d) {
    var angosta = d && d.nombre === "angosta";

    var W = angosta ? 900 : 1700;
    var cx = W / 2;
    var yUC = angosta ? 330 : 360;     // fila de unidades de control
    var yEP = angosta ? 520 : 360;     // fila de elementos de proceso
    var yMem = angosta ? 720 : 360;    // memoria
    var dxCol = angosta ? 0 : 440;     // separación entre columnas (ancho)
    var dyFila = angosta ? 92 : 150;   // separación entre EP1/EP2/EPn

    var xUC = angosta ? cx : cx - dxCol;
    var xEP = cx;
    var xMem = angosta ? cx : cx + dxCol;

    var piezas = {
      // La chapita que dice en qué cuadrante estamos. Es el hilo conductor:
      // las 4 estructuras son la misma idea con S o M en cada eje.
      cuadro: caja({
        x: angosta ? 450 : 850, y: angosta ? 150 : 150, ancho: angosta ? 820 : 1100,
        alto: angosta ? 92 : 100, radio: 14, texto: "", tamano: angosta ? 21 : 26,
        peso: 700, opacidad: 0, relleno: "superficie", color: "texto",
      }),
      // La referencia de las siglas va ABAJO, pegada a la fuente. Arriba
      // caía justo sobre la fila de UC y se leía encima de las cajas.
      refs: texto({
        x: angosta ? 450 : 850, y: angosta ? 900 : 902,
        texto: "UC unidad de control · EP elemento de proceso · " +
               "UM unidad de memoria · SI secuencia de instrucciones · " +
               "SD secuencia de datos",
        tamano: angosta ? 15 : 19, color: "suave", anchoMax: angosta ? 840 : 1500,
      }),
      nota: texto({
        x: angosta ? 450 : 850, y: angosta ? 846 : 846, texto: "",
        tamano: angosta ? 19 : 24, color: "acento", peso: 600, opacidad: 0,
        anchoMax: angosta ? 840 : 1500,
      }),
      fuente: texto({
        x: angosta ? 450 : 850, y: angosta ? 962 : 962,
        texto: "Teorías/09 Arq clase9 Procesamiento paralelo.pdf, fil. 6, 7, 9, 12, 14 y 15",
        tamano: 16, color: "suave",
      }),
    };

    // Tres filas posibles de UC, EP y memoria. Se encienden las que hagan
    // falta en cada categoría.
    var FILAS = [-1, 0, 1];
    FILAS.forEach(function (k, i) {
      var dy = k * dyFila;
      piezas["uc" + i] = caja({
        x: xUC, y: yUC + dy, ancho: angosta ? 180 : 210, alto: angosta ? 62 : 76,
        radio: 10, texto: "UC", tamano: angosta ? 22 : 26, peso: 700, opacidad: 0,
        relleno: "acento", color: "fondo",
      });
      piezas["ep" + i] = caja({
        x: xEP, y: yEP + dy, ancho: angosta ? 180 : 210, alto: angosta ? 62 : 76,
        radio: 10, texto: "EP", tamano: angosta ? 22 : 26, peso: 700, opacidad: 0,
        relleno: "acento2", color: "fondo",
      });
      piezas["ml" + i] = caja({
        x: xMem, y: yMem + dy, ancho: angosta ? 200 : 230, alto: angosta ? 62 : 76,
        radio: 10, texto: "ML", tamano: angosta ? 20 : 24, peso: 600, opacidad: 0,
        relleno: "exito", color: "fondo",
      });
      piezas["si" + i] = flecha({
        desde: { pieza: "uc" + i, lado: angosta ? "abajo" : "derecha" },
        hasta: { pieza: "ep" + i, lado: angosta ? "arriba" : "izquierda" },
        progreso: 0, grosor: 5, color: "acento",
        etiqueta: "SI", tamanoEtiqueta: angosta ? 17 : 20,
      });
      piezas["sd" + i] = flecha({
        desde: { pieza: "ep" + i, lado: angosta ? "abajo" : "derecha" },
        hasta: { pieza: "ml" + i, lado: angosta ? "arriba" : "izquierda" },
        progreso: 0, grosor: 5, color: "exito",
        etiqueta: "SD", tamanoEtiqueta: angosta ? 17 : 20,
      });
    });

    // La memoria única (UM o memoria compartida): una sola caja alta al
    // costado, para SISD, MISD y MIMD.
    piezas.um = caja({
      x: xMem, y: angosta ? 720 : 360, ancho: angosta ? 220 : 250,
      alto: angosta ? 70 : 300, radio: 12, texto: "UM", tamano: angosta ? 22 : 26,
      peso: 700, opacidad: 0, relleno: "exito", color: "fondo",
    });
    FILAS.forEach(function (k, i) {
      piezas["sdu" + i] = flecha({
        desde: { pieza: "ep" + i, lado: angosta ? "abajo" : "derecha" },
        hasta: { pieza: "um", lado: angosta ? "arriba" : "izquierda" },
        progreso: 0, grosor: 5, color: "exito",
        etiqueta: i === 1 ? "SD" : "", tamanoEtiqueta: angosta ? 17 : 20,
      });
    });

    // Apagar todo: cada categoría arma su propia figura desde cero.
    function apagar() {
      var p = [{ pieza: "um", a: { opacidad: 0 }, dur: 0.25 }];
      FILAS.forEach(function (_, i) {
        ["uc", "ep", "ml"].forEach(function (q) {
          p.push({ pieza: q + i, a: { opacidad: 0 }, en: "<", dur: 0.25 });
        });
        ["si", "sd", "sdu"].forEach(function (q) {
          p.push({ pieza: q + i, a: { progreso: 0 }, en: "<", dur: 0.25 });
        });
      });
      return p;
    }

    // Encender una figura: qué filas, qué memoria y qué rótulos.
    function armar(filas, memoria, rotUC, rotEP) {
      var p = [];
      filas.forEach(function (i) {
        p.push({ pieza: "uc" + i, a: { opacidad: 1, texto: rotUC(i) }, dur: 0.3 });
      });
      filas.forEach(function (i) {
        p.push({ pieza: "ep" + i, a: { opacidad: 1, texto: rotEP(i) },
                 en: "<", dur: 0.3 });
      });
      filas.forEach(function (i) {
        p.push({ pieza: "si" + i, a: { progreso: 1 }, dur: 0.35 });
      });
      if (memoria === "unica") {
        p.push({ pieza: "um", a: { opacidad: 1, texto: "UM" }, dur: 0.3 });
        filas.forEach(function (i) {
          p.push({ pieza: "sdu" + i, a: { progreso: 1 }, dur: 0.35 });
        });
      } else if (memoria === "compartida") {
        p.push({ pieza: "um", a: { opacidad: 1, texto: "memoria\ncompartida" }, dur: 0.3 });
        filas.forEach(function (i) {
          p.push({ pieza: "sdu" + i, a: { progreso: 1 }, dur: 0.35 });
        });
      } else {
        filas.forEach(function (i) {
          p.push({ pieza: "ml" + i, a: { opacidad: 1, texto: "ML" + (i + 1) }, dur: 0.3 });
        });
        filas.forEach(function (i) {
          p.push({ pieza: "sd" + i, a: { progreso: 1 }, dur: 0.35 });
        });
      }
      return p;
    }

    var unaUC = function () { return "UC"; };
    var variasUC = function (i) { return "UC" + (i + 1); };
    var unEP = function () { return "EP"; };
    var variosEP = function (i) { return "EP" + (i + 1); };

    return {
      titulo: "La taxonomía de Flynn",
      ancho: W,
      alto: angosta ? 1010 : 1010,
      piezas: piezas,
      linea: [
        { capitulo: "De qué se trata" },
        { subtitulo: "Flynn clasifica por dos cosas, y nada más que por dos: cuántas secuencias de instrucciones y cuántas secuencias de datos se transfieren simultáneamente." },
        { pieza: "cuadro", a: { opacidad: 1, texto: "La primera letra: cuántas secuencias de INSTRUCCIONES.\nLa segunda: cuántas secuencias de DATOS." }, dur: 0.5 },
        { espera: "subtitulo" },

        { capitulo: "SISD" },
        { pieza: "cuadro", a: { texto: "SISD — Single Instruction, Single Data", relleno: "acento", color: "fondo" }, dur: 0.4 },
        { subtitulo: "SISD: una secuencia de instrucciones y una de datos. Es el monoprocesador. La unidad de control captura, el elemento de proceso ejecuta y la unidad de memoria almacena." },
      ].concat(armar([1], "unica", unaUC, unEP)).concat([
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "Una UC, un EP, una UM. Todo en singular." } },
        { espera: "subtitulo" },

        { capitulo: "SIMD" },
      ]).concat(apagar()).concat([
        { pieza: "nota", a: { opacidad: 0 }, en: "<" },
        { pieza: "cuadro", a: { texto: "SIMD — Single Instruction, Multiple Data", relleno: "acento2" }, dur: 0.4 },
        { subtitulo: "SIMD: la unidad de control sigue siendo UNA y lee una única secuencia de instrucciones, pero varios elementos de proceso la resuelven a la vez, cada uno sobre su memoria local." },
      ]).concat(armar([0, 1, 2], "locales", unaUC, variosEP)).concat([
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "Una sola UC arriba, varios EP abajo, y cada EP con su memoria local. Vectoriales y matriciales." } },
        { espera: "subtitulo" },

        { subtitulo: "Una pregunta: en una SIMD, ¿cuántas unidades de control hay?" },
        { espera: "subtitulo" },
        { marca: "pregunta", datos: {
          pregunta: "En una máquina SIMD, ¿cuántas unidades de control hay?",
          opciones: ["Una por cada EP", "Una sola, para todos los EP"],
          correcta: 1,
          explicacion: "Una sola. Por eso es Single Instruction: la UC interpreta una única secuencia de instrucciones que múltiples EP resuelven simultáneamente, cada uno sobre su memoria local.",
        } },

        { capitulo: "MISD" },
      ]).concat(apagar()).concat([
        { pieza: "nota", a: { opacidad: 0 }, en: "<" },
        { pieza: "cuadro", a: { texto: "MISD — Multiple Instruction, Single Data", relleno: "error" }, dur: 0.4 },
        { subtitulo: "MISD: se da vuelta. Ahora hay una unidad de control por cada elemento de proceso, cada una con su propia secuencia de instrucciones, y UNA sola secuencia de datos que los atraviesa." },
      ]).concat(armar([0, 1, 2], "unica", variasUC, variosEP)).concat([
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "Es un modelo teórico: no hay registros de máquinas de este tipo." } },
        { espera: "subtitulo" },

        { capitulo: "MIMD" },
      ]).concat(apagar()).concat([
        { pieza: "nota", a: { opacidad: 0 }, en: "<" },
        { pieza: "cuadro", a: { texto: "MIMD — Multiple Instruction, Multiple Data", relleno: "exito" }, dur: 0.4 },
        { subtitulo: "MIMD: múltiples unidades de control ejecutando múltiples secuencias de instrucciones sobre múltiples secuencias de datos. Acá está el modelo de memoria compartida." },
      ]).concat(armar([0, 1, 2], "compartida", variasUC, variosEP)).concat([
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "Las MIMD se dividen según cómo organizan la memoria: compartida o distribuida. Y ésa es la forma de comunicarse." } },
        { espera: "subtitulo" },

        { subtitulo: "La pregunta del final: ¿en qué se diferencian SIMD y MIMD?" },
        { espera: "subtitulo" },
        { marca: "pregunta", datos: {
          pregunta: "¿En qué se diferencian SIMD y MIMD?",
          opciones: [
            "En la cantidad de secuencias de INSTRUCCIONES: SIMD tiene una, MIMD varias",
            "En la cantidad de procesadores",
            "En la velocidad del reloj",
          ],
          correcta: 0,
          explicacion: "Las dos tienen múltiples secuencias de datos. Lo que cambia es la primera letra: en SIMD una sola UC lee una única secuencia de instrucciones para todos los EP; en MIMD cada UC lee la suya.",
        } },
        { pieza: "nota", a: { opacidad: 1, texto: "Primera letra: instrucciones. Segunda letra: datos. Con eso se reconstruye la tabla entera." } },
        { subtitulo: "Para recordarla: la primera letra cuenta las instrucciones y la segunda cuenta los datos. Con eso sola se reconstruye la tabla entera." },
        { espera: "subtitulo" },
      ]),
    };
  });
})();
