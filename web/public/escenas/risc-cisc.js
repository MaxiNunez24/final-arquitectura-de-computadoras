/* ------------------------------------------------------------------
   RISC — la ventana de registros y el solapamiento.

   REGLA NÚMERO UNO. Todo sale de `Teorías/06 Arq clase6 RISC.pdf`:

   · fil. 32 — la solución: «Asignar a cada subrutina un banco de
               registros propio», con los 4 bancos tal cual:
                   R0–R7    registros para datos globales
                   R8–R15   registros para parámetros recibidos
                   R16–R23  registros para variables locales
                   R24–R31  registros para argumentos a pasar
               y «los registros R8 a R31 son los registros accesibles
               por la subrutina».
   · fil. 34 — el solapamiento: «Los registros temporarios del nivel j
               y los registros de parámetros del nivel j+1 son
               FÍSICAMENTE LOS MISMOS. En cambio, los registros locales
               son físicamente distintos para cada subrutina y sólo
               accesibles por ella».
   · fil. 36 — la implementación con un buffer circular.

   LO QUE LA ANIMACIÓN HACE VISIBLE: que el pasaje de parámetros entre
   j y j+1 no copia nada. Son los mismos registros físicos vistos con
   dos nombres distintos, y eso es todo el truco.
   ------------------------------------------------------------------ */

(function () {
  "use strict";
  if (!window.Motor) return;
  var M = window.Motor;
  var caja = M.caja, texto = M.texto, flecha = M.flecha;

  M.registrar("ventana-registros", function (d) {
    var angosta = d && d.nombre === "angosta";

    var W = angosta ? 900 : 1700;
    var cx = W / 2;
    var AB = angosta ? 300 : 360;         // ancho de un banco
    var HB = angosta ? 78 : 92;           // alto de un banco
    var dy = angosta ? 86 : 100;          // separación vertical entre bancos
    var xJ = angosta ? 230 : cx - 300;    // columna del nivel j
    var xJ1 = angosta ? 650 : cx + 300;   // columna del nivel j+1
    var y0 = angosta ? 330 : 350;

    // Los 4 bancos de la fil. 32, en su orden.
    var BANCOS = [
      ["R0–R7", "datos globales"],
      ["R8–R15", "parámetros recibidos"],
      ["R16–R23", "variables locales"],
      ["R24–R31", "argumentos a pasar"],
    ];

    var piezas = {
      cartel: caja({
        x: cx, y: angosta ? 180 : 190, ancho: angosta ? 840 : 1200,
        alto: angosta ? 84 : 92, radio: 14, texto: "", tamano: angosta ? 20 : 25,
        peso: 700, opacidad: 0, relleno: "superficie", color: "texto",
      }),
      rotJ: texto({ x: xJ, y: y0 - (angosta ? 62 : 70), texto: "subrutina j",
                    tamano: angosta ? 21 : 25, peso: 700, opacidad: 0 }),
      rotJ1: texto({ x: xJ1, y: y0 - (angosta ? 62 : 70), texto: "subrutina j+1",
                     tamano: angosta ? 21 : 25, peso: 700, opacidad: 0 }),
      nota: texto({ x: cx, y: angosta ? 830 : 860, texto: "", tamano: angosta ? 19 : 24,
                    color: "acento", peso: 600, opacidad: 0,
                    anchoMax: angosta ? 840 : 1500 }),
      fuente: texto({ x: cx, y: angosta ? 900 : 930,
                      texto: "Teorías/06 Arq clase6 RISC.pdf, fil. 32, 34 y 36",
                      tamano: 16, color: "suave" }),
    };

    // Los bancos de cada nivel. El de j+1 arranca desplazado hacia arriba:
    // su banco de parámetros tiene que caer EXACTAMENTE donde está el de
    // argumentos de j, porque son los mismos registros.
    BANCOS.forEach(function (b, i) {
      piezas["j" + i] = caja({
        x: xJ, y: y0 + i * dy, ancho: AB, alto: HB, radio: 10,
        texto: b[0] + "\n" + b[1], tamano: angosta ? 16 : 19, peso: 600, opacidad: 0,
        relleno: i === 0 ? "superficie" : (i === 3 ? "alerta" : "acento"),
        color: i === 0 ? "texto" : "fondo",
      });
      // j+1 sube 3 bancos: su "parámetros recibidos" (i=1) queda a la
      // altura del "argumentos a pasar" de j (i=3).
      piezas["k" + i] = caja({
        x: xJ1, y: y0 + (i + 2) * dy, ancho: AB, alto: HB, radio: 10,
        texto: b[0] + "\n" + b[1], tamano: angosta ? 16 : 19, peso: 600, opacidad: 0,
        relleno: i === 0 ? "superficie" : (i === 1 ? "alerta" : "acento2"),
        color: i === 0 ? "texto" : "fondo",
      });
    });

    // El lazo que une los dos bancos que son el MISMO hardware.
    piezas.mismo = flecha({
      desde: { pieza: "j3", lado: angosta ? "derecha" : "derecha" },
      hasta: { pieza: "k1", lado: angosta ? "izquierda" : "izquierda" },
      progreso: 0, grosor: 7, color: "alerta", curvatura: angosta ? 0.3 : 0.5,
      etiqueta: "los MISMOS registros físicos", tamanoEtiqueta: angosta ? 17 : 21,
    });

    piezas.accesible = caja({
      x: xJ, y: y0 + 2 * dy, ancho: AB + (angosta ? 26 : 34),
      alto: 3 * dy + (angosta ? 6 : 10), radio: 14, texto: "",
      relleno: "", borde: "exito", grosorBorde: 4, opacidad: 0,
    });

    function mostrar(pref, n) {
      var p = [];
      for (var i = 0; i < n; i++) {
        p.push({ pieza: pref + i, a: { opacidad: 1 }, dur: 0.3 });
      }
      return p;
    }

    return {
      titulo: "La ventana de registros",
      ancho: W,
      alto: angosta ? 960 : 990,
      piezas: piezas,
      linea: [
        { capitulo: "Un banco por subrutina" },
        { subtitulo: "La ventana de registros consiste en asignarle a cada subrutina un banco de registros propio, partido en cuatro." },
        { pieza: "rotJ", a: { opacidad: 1 }, dur: 0.3 },
      ].concat(mostrar("j", 4)).concat([
        { espera: "subtitulo" },
        { subtitulo: "Erre cero a erre siete son los datos globales. Erre ocho a erre quince, los parámetros que la subrutina recibió. Erre dieciséis a erre veintitrés, sus variables locales. Y erre veinticuatro a erre treinta y uno, los argumentos que va a pasar." },
        { espera: "subtitulo" },
        { pieza: "accesible", a: { opacidad: 1 }, dur: 0.5 },
        { subtitulo: "Los registros erre ocho a erre treinta y uno son los accesibles por la subrutina. Los globales los ve todo el mundo." },
        { espera: "subtitulo" },

        { capitulo: "El solapamiento" },
        { pieza: "accesible", a: { opacidad: 0 }, dur: 0.3 },
        { subtitulo: "Ahora la subrutina j llama a otra, la j más uno. Mirá dónde cae su banco de parámetros." },
        { pieza: "rotJ1", a: { opacidad: 1 }, dur: 0.3 },
      ]).concat(mostrar("k", 4)).concat([
        { espera: "subtitulo" },
        { pieza: "mismo", a: { progreso: 1 }, dur: 0.9 },
        { pieza: "cartel", a: { opacidad: 1, texto: "Los registros de ARGUMENTOS A PASAR de j\ny los de PARÁMETROS RECIBIDOS de j+1 son físicamente los mismos.", relleno: "alerta", color: "fondo" }, dur: 0.5 },
        { subtitulo: "Los registros de argumentos a pasar del nivel j y los de parámetros recibidos del nivel j más uno son físicamente los mismos. No se copia nada: son el mismo hardware con dos nombres." },
        { espera: "subtitulo" },

        { pieza: "nota", a: { opacidad: 1, texto: "En cambio los locales son distintos para cada subrutina, y sólo accesibles por ella." } },
        { subtitulo: "En cambio los registros locales sí son físicamente distintos para cada subrutina, y sólo accesibles por ella." },
        { espera: "subtitulo" },

        { subtitulo: "Una pregunta: cuando j le pasa un argumento a j más uno, ¿qué pasa en el hardware?" },
        { espera: "subtitulo" },
        { marca: "pregunta", datos: {
          pregunta: "Cuando j le pasa un argumento a j+1, ¿qué pasa en el hardware?",
          opciones: [
            "Se copia de un banco al otro",
            "No se copia nada: el banco de argumentos de j ES el de parámetros de j+1",
            "Se apila en memoria",
          ],
          correcta: 1,
          explicacion: "No hay copia ni acceso a memoria. Los dos bancos son los mismos registros físicos vistos desde dos niveles: ése es el ahorro de la ventana de registros, y por eso a RISC le conviene tener muchos registros.",
        } },

        { capitulo: "El buffer circular" },
        { pieza: "cartel", a: { texto: "Se implementa con un buffer circular:\nlas ventanas se solapan de a pares y dan la vuelta.", relleno: "acento2" }, dur: 0.5 },
        { subtitulo: "Y todo esto se implementa con un buffer circular: las ventanas se solapan de a pares y, cuando se acaban, dan la vuelta." },
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "Si no se copia nada, el pasaje de parámetros sale gratis. Ése es el punto." } },
        { subtitulo: "Si no se copia nada, el pasaje de parámetros entre subrutinas sale gratis. Ése es el punto de toda la ventana." },
        { espera: "subtitulo" },
      ]),
    };
  });
})();
