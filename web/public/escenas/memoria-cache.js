/* ------------------------------------------------------------------
   Memoria caché — las 3 correspondencias, animadas.

   REGLA NÚMERO UNO: todos los números salen de la cátedra. El ejemplo es
   el que compara las 3 políticas sobre un mismo sistema en
   `Teorías/07 Arq clase7 Memoria.pdf`, fil. 42–55:

       MP de 2 GB (31 bits) · bloques de 1 KB (10 bits) · MC de 4 KB, 4 bloques

   y el reparto de bits de cada política es el de esa misma filmina:

       Directa      2 bits n.º bloque/grupo + 19 bits n.º grupo
       Asociativa   21 bits n.º de bloque
       2 conjuntos  1 bit n.º bloque/grupo + 20 bits n.º grupo

   La regla de la directa —«N.º línea caché = N.º bloque en módulo N.º
   líneas caché»— también es textual de la teoría.

   Nada de lo que se ve acá se inventó para que quedara lindo.
   ------------------------------------------------------------------ */

(function () {
  "use strict";
  if (!window.Motor) return;
  var M = window.Motor;
  var caja = M.caja, texto = M.texto, flecha = M.flecha;

  // El bloque que se va a buscar en todo el ejemplo. 6 está elegido a
  // propósito: con 4 líneas, 6 mod 4 = 2, y 2 mod 4 = 2 también. Eso permite
  // mostrar después el caso malo de la directa que describe la teoría, dos
  // bloques distintos peleando por la misma línea.
  var BLOQUE = 6;
  var LINEAS = 4;

  function lineasCache(x, y0, sep) {
    var p = {};
    for (var i = 0; i < LINEAS; i++) {
      p["l" + i] = caja({
        x: x, y: y0 + i * sep, ancho: 320, alto: 76, radio: 10,
        texto: "línea " + i, tamano: 26, color: "suave",
        relleno: "fondo", borde: "borde",
      });
    }
    return p;
  }

  function bloquesMP(x, y0, sep, desde, hasta) {
    var p = {};
    for (var i = desde; i <= hasta; i++) {
      p["b" + i] = caja({
        x: x, y: y0 + (i - desde) * sep, ancho: 260, alto: 54, radio: 8,
        texto: "bloque " + i, tamano: 22,
        relleno: i === BLOQUE ? "acento" : "superficie",
        color: i === BLOQUE ? "fondo" : "texto",
        borde: "borde", grosorBorde: 2,
      });
    }
    return p;
  }

  // =================================================================
  // 1) Las 3 correspondencias
  // =================================================================
  M.registrar("cache-correspondencias", function (d) {
    var angosta = d && d.nombre === "angosta";
    var xMP = angosta ? 320 : 300;
    var xMC = angosta ? 320 : 1080;
    var yMC = angosta ? 1180 : 300;

    var piezas = Object.assign(
      {
        titMP: texto({ x: xMP, y: 150, texto: "Memoria principal", tamano: 30, peso: 700 }),
        subMP: texto({ x: xMP, y: 190, texto: "2 GB · bloques de 1 KB", tamano: 22, color: "suave" }),
        titMC: texto({ x: xMC, y: yMC - 150, texto: "Memoria caché", tamano: 30, peso: 700 }),
        subMC: texto({ x: xMC, y: yMC - 110, texto: "4 KB · 4 bloques", tamano: 22, color: "suave" }),

        // El reparto de bits de la dirección, que es lo que cambia entre políticas.
        // Los tres campos conservan su ancho toda la escena: sólo cambian de
        // texto y de opacidad. Ensanchar el del tag lo sacaba del lienzo en
        // angosto, donde el centro está en x=180.
        campo1: caja({ x: angosta ? 190 : 620, y: 60, ancho: 300, alto: 70, radio: 8,
                       texto: "", tamano: 24, relleno: "superficie", opacidad: 0 }),
        campo2: caja({ x: angosta ? 470 : 920, y: 60, ancho: 220, alto: 70, radio: 8,
                       texto: "", tamano: 24, relleno: "superficie", opacidad: 0 }),
        campo3: caja({ x: angosta ? 710 : 1180, y: 60, ancho: 220, alto: 70, radio: 8,
                       texto: "", tamano: 24, relleno: "superficie", opacidad: 0 }),

        // La regla va en su propia franja DEBAJO de las dos columnas. Puesta a
        // media altura se montaba encima de los bloques y de la flecha: en
        // ancho, la columna de MP llega hasta y≈750.
        regla: texto({ x: angosta ? 450 : 750, y: angosta ? yMC + 420 : 820,
                       texto: "", tamano: 26,
                       color: "acento", peso: 600, opacidad: 0, anchoMax: angosta ? 800 : 1300 }),

        fuente: texto({
          x: angosta ? 450 : 750, y: angosta ? 1700 : 905,
          texto: "Teorías/07 Arq clase7 Memoria.pdf, fil. 42–55",
          tamano: 18, color: "suave",
        }),
      },
      bloquesMP(xMP, 260, 66, 0, 7),
      lineasCache(xMC, yMC, 96)
    );

    piezas.viaje = flecha({ desde: "b" + BLOQUE, hasta: "l2", progreso: 0, grosor: 6,
                            color: "acento", curvatura: angosta ? 0.35 : 0.2 });

    return {
      titulo: "Las 3 correspondencias de caché",
      ancho: angosta ? 900 : 1500,
      alto: angosta ? 1780 : 950,
      piezas: piezas,
      linea: [
        { capitulo: "El problema" },
        { subtitulo: "La caché entra 4 bloques. La memoria principal tiene millones. ¿Dónde se guarda el bloque 6?" },
        { pieza: "b" + BLOQUE, a: { resaltado: 1 }, dur: 0.6 },
        { espera: "subtitulo" },

        // ---------------- Directa ----------------
        { capitulo: "Correspondencia directa" },
        { pieza: "campo1", a: { opacidad: 1, texto: "Tag · 19 bits" } },
        { pieza: "campo2", a: { opacidad: 1, texto: "Línea · 2" }, en: "<0.15" },
        { pieza: "campo3", a: { opacidad: 1, texto: "Palabra · 10" }, en: "<0.15" },
        { subtitulo: "La dirección se parte en 3 campos. Los 2 bits del medio dicen la línea: no hay nada que elegir." },
        { espera: "subtitulo" },
        { pieza: "regla", a: { opacidad: 1, texto: "N.º línea = n.º de bloque «en módulo» n.º de líneas   →   6 mod 4 = 2" } },
        { espera: "subtitulo" },
        { pieza: "viaje", a: { progreso: 1 }, dur: 1.1 },
        { pieza: "l2", a: { relleno: "acento", color: "fondo", texto: "línea 2 · bloque 6" }, dur: 0.5 },
        { subtitulo: "El bloque 6 sólo puede ir a la línea 2. Simple y barata, pero sin libertad." },
        { espera: "subtitulo" },

        { marca: "pregunta", datos: {
          pregunta: "Con esta caché de 4 líneas, ¿a qué línea va el bloque 10?",
          opciones: ["A la 0", "A la 2", "A cualquiera que esté libre"],
          correcta: 1,
          explicacion: "10 mod 4 = 2. Igual que el bloque 6: los dos pelean por la misma línea, y eso es exactamente el caso malo que describe la teoría.",
        } },

        { subtitulo: "Si un programa usa el 6 y el 10 alternadamente, cada acceso saca al otro. Las pérdidas son enormes." },
        { pieza: "l2", a: { resaltado: 1 }, dur: 0.4 },
        { espera: "subtitulo" },
        { pieza: "l2", a: { resaltado: 0, relleno: "fondo", color: "suave", texto: "línea 2" }, dur: 0.4 },
        { pieza: "viaje", a: { progreso: 0 }, en: "<" },
        { pieza: "regla", a: { opacidad: 0 }, en: "<" },

        // ---------------- Asociativa ----------------
        { capitulo: "Totalmente asociativa" },
        { pieza: "campo1", a: { texto: "Tag · 21 bits" } },
        { pieza: "campo2", a: { opacidad: 0 }, en: "<" },
        { pieza: "campo3", a: { texto: "Palabra · 10" }, en: "<" },
        { subtitulo: "Ahora son 2 campos. Desaparece el campo que fijaba la posición: ya no hace falta." },
        { espera: "subtitulo" },
        { pieza: "viaje", a: { hasta: "l0", progreso: 1 }, dur: 0.9 },
        { pieza: "l0", a: { relleno: "acento", color: "fondo", texto: "línea 0 · bloque 6" }, dur: 0.4 },
        { subtitulo: "El bloque va a cualquier línea libre. Libertad absoluta para asignar y reemplazar." },
        { espera: "subtitulo" },
        { pieza: "l0", a: { resaltado: 1 }, dur: 0.3 },
        { pieza: "l1", a: { resaltado: 1 }, en: "<0.1", dur: 0.3 },
        { pieza: "l2", a: { resaltado: 1 }, en: "<0.1", dur: 0.3 },
        { pieza: "l3", a: { resaltado: 1 }, en: "<0.1", dur: 0.3 },
        { subtitulo: "El precio: para buscarlo hay que comparar el tag contra TODAS las etiquetas a la vez. Eso pide una memoria asociativa (CAM): compleja y cara." },
        { espera: "subtitulo" },

        { marca: "pregunta", datos: {
          pregunta: "¿Por qué la totalmente asociativa tiene 2 campos y no 3?",
          opciones: [
            "Porque el bloque va a cualquier lado: no hace falta un campo que fije la posición",
            "Porque la palabra se guarda aparte",
            "Porque usa menos bits de dirección en total",
          ],
          correcta: 0,
          explicacion: "El campo del medio existe sólo para decir DÓNDE va el bloque. Si puede ir a cualquier lado, sobra.",
        } },

        { pieza: "l0", a: { resaltado: 0, relleno: "fondo", color: "suave", texto: "línea 0" }, dur: 0.4 },
        { pieza: "l1", a: { resaltado: 0 }, en: "<" },
        { pieza: "l2", a: { resaltado: 0 }, en: "<" },
        { pieza: "l3", a: { resaltado: 0 }, en: "<" },
        { pieza: "viaje", a: { progreso: 0 }, en: "<" },

        // ---------------- Por conjuntos ----------------
        { capitulo: "Asociativa por conjuntos (2 vías)" },
        { pieza: "campo1", a: { texto: "Tag · 20 bits" } },
        { pieza: "campo2", a: { opacidad: 1, texto: "Conj. · 1" }, en: "<" },
        { pieza: "campo3", a: { texto: "Palabra · 10" }, en: "<" },
        { subtitulo: "Vuelven los 3 campos, pero el del medio es más chico: con 2 conjuntos alcanza 1 bit." },
        { espera: "subtitulo" },
        { pieza: "l0", a: { texto: "conjunto 0 · línea 0" }, dur: 0.3 },
        { pieza: "l1", a: { texto: "conjunto 0 · línea 1" }, en: "<" },
        { pieza: "l2", a: { texto: "conjunto 1 · línea 0" }, en: "<" },
        { pieza: "l3", a: { texto: "conjunto 1 · línea 1" }, en: "<" },
        { pieza: "regla", a: { opacidad: 1, texto: "6 mod 2 = 0   →   conjunto 0, y dentro del conjunto, la línea que esté libre" } },
        { espera: "subtitulo" },
        { pieza: "viaje", a: { hasta: "l1", progreso: 1 }, dur: 0.9 },
        { pieza: "l0", a: { resaltado: 1 }, dur: 0.3 },
        { pieza: "l1", a: { resaltado: 1, relleno: "acento", color: "fondo" }, en: "<", dur: 0.3 },
        { subtitulo: "El conjunto es fijo, como en la directa. La línea dentro del conjunto es libre, como en la asociativa. Combina lo mejor de las dos." },
        { espera: "subtitulo" },
      ],
    };
  });
})();
