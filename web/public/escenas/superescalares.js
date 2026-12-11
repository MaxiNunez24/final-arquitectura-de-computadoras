/* ------------------------------------------------------------------
   Superescalares — segmentada vs. supersegmentada vs. superescalar.

   REGLA NÚMERO UNO. Todo sale de
   `Teorías/08 Arq clase8 Procesadores Superescalares.pdf`:

   · fil. 9  — máquina base segmentada: «En cada ciclo T se ingresa una
               nueva instrucción, y también se resuelve solo una».
               Las 6 etapas con sus nombres: F búsqueda, D decodificación,
               EA dirección efectiva, E ejecución, M memoria, WB post
               escritura.
   · fil. 10 — supersegmentada: «cada ciclo se divide en fracciones más
               chicas, en las que se inician nuevas instrucciones. Por
               ejemplo, un procesador supersegmentado de grado 2 acepta
               una nueva instrucción en cada semiciclo de reloj».
   · fil. 11 — «El tiempo para las instrucciones individuales no varía,
               pero aumenta el grado del paralelismo de la máquina
               temporal». Y el límite: la tecnología.
   · fil. 12 — superescalar: «en cada ciclo se inician más de 1
               instrucción. Por ejemplo, un procesador superescalar de
               grado 2 inicia 2 nuevas instrucciones en cada ciclo».
   · fil. 16 — «múltiples unidades funcionales, cada una implementada
               como un cauce segmentado».
   · fil. 18 — la comparación de las tres, que es el dibujo que esto anima.

   LOS DESPLAZAMIENTOS SON LOS DE LAS FILMINAS, no inventados: en la base
   cada instrucción entra 1 ciclo después; en la supersegmentada, medio
   ciclo después; en la superescalar, dos arrancan en el MISMO ciclo y la
   tercera un ciclo más tarde. Son los tres diagramas de fil. 9, 10 y 12.
   ------------------------------------------------------------------ */

(function () {
  "use strict";
  if (!window.Motor) return;
  var M = window.Motor;
  var caja = M.caja, texto = M.texto;

  // Las 6 etapas de la clase 8 (que NO son las 5 del nanoMIPS de la clase 4).
  var ETAPAS = ["F", "D", "EA", "E", "M", "WB"];

  M.registrar("superescalar-comparacion", function (d) {
    var angosta = d && d.nombre === "angosta";

    var W = angosta ? 66 : 86;     // ancho de celda = 1 ciclo
    var H = angosta ? 40 : 50;
    var x0 = angosta ? 150 : 300;  // centro de la celda del ciclo 1
    var dy = angosta ? 48 : 58;    // alto entre instrucciones de un mismo bloque

    // Los tres bloques, uno debajo del otro. Cada uno necesita ~120 de
    // cabecera: con menos, el rótulo y su subtítulo pisan la primera fila
    // de celdas. Ya pasó.
    var yBase = angosta ? 300 : 310;
    var ySuper = angosta ? 564 : 624;
    var yEsc = angosta ? 828 : 938;

    var piezas = {
      leyenda: texto({
        x: angosta ? 450 : 850, y: angosta ? 120 : 130,
        texto: "F búsqueda · D decodificación · EA dirección efectiva · " +
               "E ejecución · M memoria · WB post escritura",
        tamano: angosta ? 17 : 20, color: "suave",
        anchoMax: angosta ? 840 : 1500,
      }),
      regla: texto({ x: angosta ? 60 : 180, y: yBase - (angosta ? 42 : 45),
                     texto: "ciclos →", tamano: angosta ? 15 : 18, color: "suave",
                     alineacion: angosta ? "centro" : "fin" }),
    };

    // La regla de ciclos, arriba del primer bloque. Los tres bloques usan la
    // misma escala horizontal, así que con numerarla una vez alcanza.
    for (var c = 0; c < (angosta ? 10 : 12); c++) {
      piezas["n" + c] = texto({
        x: x0 + c * W, y: yBase - (angosta ? 42 : 45), texto: String(c + 1),
        tamano: angosta ? 15 : 18, color: "suave",
      });
    }

    // Un bloque = un rótulo, un subtítulo y N instrucciones desplazadas.
    // `offsets` está en CICLOS y admite medios: 0.5 es el semiciclo de la
    // supersegmentada de grado 2.
    function bloque(id, y, titulo, sub, offsets, relleno) {
      piezas[id + "T"] = texto({
        x: angosta ? 450 : 850, y: y - (angosta ? 105 : 115), texto: titulo,
        tamano: angosta ? 22 : 26, peso: 700, opacidad: 0,
      });
      piezas[id + "S"] = texto({
        x: angosta ? 450 : 850, y: y - (angosta ? 75 : 85), texto: sub,
        tamano: angosta ? 16 : 19, color: "acento", opacidad: 0,
        anchoMax: angosta ? 840 : 1400,
      });
      offsets.forEach(function (off, i) {
        piezas[id + "r" + i] = texto({
          x: angosta ? 60 : 180, y: y + i * dy, texto: "I" + (i + 1),
          tamano: angosta ? 17 : 20, color: "suave", peso: 600, opacidad: 0,
          alineacion: angosta ? "centro" : "fin",
        });
        ETAPAS.forEach(function (e, k) {
          piezas[id + i + "_" + k] = caja({
            x: x0 + (k + off) * W, y: y + i * dy,
            ancho: W - 8, alto: H, radio: 6,
            texto: e, tamano: angosta ? 15 : 18, peso: 700, opacidad: 0,
            relleno: relleno, color: "fondo",
          });
        });
      });
    }

    // fil. 9: una instrucción nueva por ciclo.
    bloque("b", yBase, "Máquina base — segmentada",
           "En cada ciclo T entra una instrucción nueva, y se resuelve una.",
           [0, 1, 2, 3], "acento");

    // fil. 10: grado 2, una nueva por SEMIciclo.
    bloque("s", ySuper, "Supersegmentada de grado 2",
           "El ciclo se parte en fracciones: entra una nueva en cada semiciclo.",
           [0, 0.5, 1, 1.5], "acento2");

    // fil. 12: grado 2, DOS nuevas en el mismo ciclo.
    bloque("e", yEsc, "Superescalar de grado 2",
           "En cada ciclo se inician 2 instrucciones, en cauces distintos.",
           [0, 0, 1, 1], "exito");

    piezas.nota = texto({
      x: angosta ? 450 : 850, y: angosta ? 1040 : 1180, texto: "", tamano: angosta ? 19 : 23,
      color: "acento", peso: 600, opacidad: 0, anchoMax: angosta ? 840 : 1500,
    });
    piezas.fuente = texto({
      x: angosta ? 450 : 850, y: angosta ? 1085 : 1225,
      texto: "Teorías/08 Arq clase8 Procesadores Superescalares.pdf, fil. 9–12, 16 y 18",
      tamano: 16, color: "suave",
    });

    // Encender un bloque: el rótulo, y después las instrucciones una por una.
    function encender(id, n) {
      var pasos = [
        { pieza: id + "T", a: { opacidad: 1 }, dur: 0.35 },
        { pieza: id + "S", a: { opacidad: 1 }, en: "<", dur: 0.35 },
      ];
      for (var i = 0; i < n; i++) {
        pasos.push({ pieza: id + "r" + i, a: { opacidad: 1 }, dur: 0.2 });
        for (var k = 0; k < ETAPAS.length; k++) {
          pasos.push({ pieza: id + i + "_" + k, a: { opacidad: 1 },
                       en: k === 0 ? "<" : undefined, dur: 0.12 });
        }
      }
      return pasos;
    }

    return {
      titulo: "Segmentada, supersegmentada y superescalar",
      ancho: angosta ? 900 : 1700,
      alto: angosta ? 1140 : 1280,
      piezas: piezas,
      linea: [
        { capitulo: "La máquina base" },
        { subtitulo: "Arrancamos por la máquina base segmentada: seis etapas, y en cada ciclo de reloj entra una instrucción nueva." },
      ].concat(encender("b", 4)).concat([
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "una por ciclo" }, dur: 0.4 },
        { subtitulo: "Mirá la escalera: cada instrucción arranca un ciclo después que la anterior. En cada ciclo entra una, y se resuelve una." },
        { espera: "subtitulo" },

        { capitulo: "Supersegmentada" },
        { pieza: "nota", a: { opacidad: 0 }, dur: 0.3 },
        { subtitulo: "La supersegmentada parte el ciclo en fracciones más chicas. De grado 2, acepta una instrucción nueva en cada semiciclo." },
      ]).concat(encender("s", 4)).concat([
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "escalones de medio ciclo" }, dur: 0.4 },
        { subtitulo: "La escalera es la misma, pero los escalones son la mitad de altos. El tiempo de cada instrucción no cambia: lo que aumenta es el paralelismo temporal de la máquina." },
        { espera: "subtitulo" },

        { subtitulo: "Una pregunta: en la supersegmentada, ¿una instrucción tarda menos que en la base?" },
        { espera: "subtitulo" },
        { marca: "pregunta", datos: {
          pregunta: "En la supersegmentada, ¿una instrucción tarda menos que en la base?",
          opciones: ["Sí, la mitad", "No: tarda lo mismo; lo que cambia es cada cuánto entra una nueva"],
          correcta: 1,
          explicacion: "La filmina 11 lo dice así: el tiempo para las instrucciones individuales no varía, pero aumenta el grado del paralelismo de la máquina temporal. El cauce se hace más profundo, y el límite es la tecnología.",
        } },

        { capitulo: "Superescalar" },
        { pieza: "nota", a: { opacidad: 0 }, dur: 0.3 },
        { subtitulo: "La superescalar no parte el ciclo: arranca más de una instrucción en el MISMO ciclo. De grado 2, dos por ciclo." },
      ]).concat(encender("e", 4)).concat([
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "dos por ciclo, en cauces distintos" }, dur: 0.4 },
        { subtitulo: "Ya no hay escalera de a una: hay dos instrucciones arrancando a la par. Eso necesita múltiples unidades funcionales, cada una implementada como un cauce segmentado." },
        { espera: "subtitulo" },

        { subtitulo: "La pregunta del final: ¿cuál es la diferencia de fondo entre supersegmentada y superescalar?" },
        { espera: "subtitulo" },
        { marca: "pregunta", datos: {
          pregunta: "¿Cuál es la diferencia de fondo entre supersegmentada y superescalar?",
          opciones: [
            "La supersegmentada parte el ciclo en fracciones; la superescalar inicia varias instrucciones en el mismo ciclo",
            "Son lo mismo con otro nombre",
            "La superescalar tiene más etapas",
          ],
          correcta: 0,
          explicacion: "Una subdivide el TIEMPO (más fracciones de ciclo, cauce más profundo); la otra replica el HARDWARE (varias unidades funcionales que arrancan a la vez). Por eso la superescalar necesita múltiples unidades funcionales y la supersegmentada no.",
        } },

        { pieza: "nota", a: { opacidad: 1, texto: "Una subdivide el tiempo. La otra replica el hardware." }, dur: 0.5 },
        { subtitulo: "Una subdivide el tiempo; la otra replica el hardware. Ésa es la frase para el final." },
        { espera: "subtitulo" },
      ]),
    };
  });
})();
