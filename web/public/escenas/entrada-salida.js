/* ------------------------------------------------------------------
   E/S — las 3 técnicas de gestión de la transferencia.

   REGLA NÚMERO UNO: `Teorías/03 Arq clase3 EntradaSalida.pdf`, fil. 24–32
   y 44. Los 6 pasos de la técnica con espera son los de la filmina, en su
   orden, y la frase «durante la espera la CPU permanece ociosa (no
   deseable)» es textual.

   El corte que la teoría marca y que la animación hace visible: las 2
   primeras técnicas requieren intervención directa de la CPU en CADA dato;
   la tercera, no.
   ------------------------------------------------------------------ */

(function () {
  "use strict";
  if (!window.Motor) return;
  var M = window.Motor;
  var caja = M.caja, texto = M.texto, flecha = M.flecha;

  M.registrar("es-tres-tecnicas", function (d) {
    var angosta = d && d.nombre === "angosta";

    var xCpu = angosta ? 230 : 300;
    var xMod = angosta ? 660 : 850;
    var xPer = angosta ? 660 : 1380;
    var yFila = angosta ? 340 : 400;
    var yPer = angosta ? 620 : 400;
    var yMem = angosta ? 620 : 700;

    var piezas = {
      cpu: caja({ x: xCpu, y: yFila, ancho: 300, alto: 170, radio: 14,
                  texto: "CPU", tamano: 32, peso: 700 }),
      mod: caja({ x: xMod, y: yFila, ancho: 300, alto: 170, radio: 14,
                  texto: "módulo\nde E/S", tamano: 26, peso: 600 }),
      per: caja({ x: xPer, y: yPer, ancho: 280, alto: 150, radio: 14,
                  texto: "periférico", tamano: 24, color: "suave" }),
      mem: caja({ x: angosta ? 230 : 300, y: yMem, ancho: 300, alto: 150, radio: 14,
                  texto: "memoria", tamano: 26, color: "suave" }),

      // Lo que la CPU está haciendo mientras tanto: es el punto de todo.
      estado: caja({ x: xCpu, y: yFila - 150, ancho: 340, alto: 70, radio: 999,
                     texto: "", tamano: 22, peso: 600, opacidad: 0,
                     relleno: "alerta", color: "fondo" }),

      pregunta: flecha({ desde: "cpu", hasta: "mod", progreso: 0, grosor: 5,
                         color: "suave", etiqueta: "¿estás listo?", tamanoEtiqueta: 20 }),
      respuesta: flecha({ desde: { pieza: "mod", lado: angosta ? "izquierda" : "abajo" },
                          hasta: { pieza: "cpu", lado: angosta ? "derecha" : "abajo" },
                          progreso: 0, grosor: 5, color: "error",
                          etiqueta: "todavía no", tamanoEtiqueta: 20, ladoEtiqueta: -1 }),
      intr: flecha({ desde: "mod", hasta: "cpu", progreso: 0, grosor: 6, color: "alerta",
                     etiqueta: "interrupción", tamanoEtiqueta: 21 }),
      dato: flecha({ desde: "mod", hasta: "cpu", progreso: 0, grosor: 6, color: "acento",
                     etiqueta: "1 dato", tamanoEtiqueta: 21, ladoEtiqueta: -1 }),
      directo: flecha({ desde: "mod", hasta: "mem", progreso: 0, grosor: 7, color: "exito",
                        etiqueta: "el bloque, sin pasar por la CPU", tamanoEtiqueta: 20,
                        curvatura: angosta ? 0 : -0.3 }),

      nota: texto({ x: angosta ? 450 : 840, y: angosta ? 860 : 900, texto: "", tamano: 26,
                    color: "acento", peso: 600, opacidad: 0, anchoMax: angosta ? 820 : 1500 }),
      fuente: texto({ x: angosta ? 450 : 840, y: angosta ? 930 : 960,
                      texto: "Teorías/03 Arq clase3 EntradaSalida.pdf, fil. 24–32 y 44",
                      tamano: 17, color: "suave" }),
    };

    // El lazo de comprobación: preguntar y que digan que no, tres veces.
    var lazo = [];
    for (var i = 0; i < 3; i++) {
      lazo.push({ pieza: "pregunta", a: { progreso: 1 }, dur: 0.45 });
      lazo.push({ pieza: "respuesta", a: { progreso: 1 }, dur: 0.45 });
      lazo.push({ pieza: "pregunta", a: { progreso: 0 }, dur: 0.2 });
      lazo.push({ pieza: "respuesta", a: { progreso: 0 }, en: "<", dur: 0.2 });
    }

    return {
      titulo: "Las 3 técnicas de gestión de la E/S",
      ancho: angosta ? 900 : 1700,
      alto: angosta ? 1020 : 1050,
      piezas: piezas,
      linea: [
        { capitulo: "1 · Programada con espera" },
        { pieza: "estado", a: { opacidad: 1, texto: "CPU: ociosa" }, dur: 0.5 },
        { subtitulo: "La CPU pregunta por el estado del periférico, y si no está listo vuelve a preguntar. Ése es el lazo." },
      ].concat(lazo).concat([
        { espera: "subtitulo" },
        { pieza: "pregunta", a: { progreso: 1 }, dur: 0.4 },
        { pieza: "dato", a: { progreso: 1 }, dur: 0.7 },
        { subtitulo: "Cuando por fin está listo, la CPU transfiere UN dato. Y si quedan más, vuelve al paso 1." },
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "Durante la espera la CPU permanece ociosa. Es la frase de la filmina, y es el problema que las otras dos técnicas vienen a resolver." } },
        { espera: "subtitulo" },

        { marca: "pregunta", datos: {
          pregunta: "¿Qué hace la CPU mientras el periférico no está listo?",
          opciones: ["Otra tarea", "Preguntar de nuevo, en un lazo", "Se apaga"],
          correcta: 1,
          explicacion: "Vuelve al paso 1 y pregunta otra vez. Queda ociosa dando vueltas en ese lazo, y eso es justamente lo no deseable.",
        } },

        { pieza: "pregunta", a: { progreso: 0 }, dur: 0.3 },
        { pieza: "dato", a: { progreso: 0 }, en: "<" },
        { pieza: "nota", a: { opacidad: 0 }, en: "<" },

        { capitulo: "2 · Administrada por interrupción" },
        { pieza: "estado", a: { texto: "CPU: en otra tarea", relleno: "exito" }, dur: 0.5 },
        { subtitulo: "Ahora no hay lazo. La CPU se va a hacer otra cosa y el módulo la llama cuando está listo." },
        { espera: "subtitulo" },
        { pieza: "intr", a: { progreso: 1 }, dur: 0.8 },
        { pieza: "estado", a: { texto: "CPU: atiende", relleno: "alerta" }, dur: 0.4 },
        { pieza: "dato", a: { progreso: 1 }, dur: 0.7 },
        { subtitulo: "Desaparece el lazo de comprobación, pero ojo: la CPU SIGUE transfiriendo cada dato, de a uno." },
        { espera: "subtitulo" },

        { marca: "pregunta", datos: {
          pregunta: "Al pasar de espera a interrupción, ¿la CPU deja de intervenir en cada dato?",
          opciones: ["Sí, ya no toca los datos", "No: sigue transfiriendo cada dato; lo que desaparece es el lazo"],
          correcta: 1,
          explicacion: "Las dos primeras técnicas requieren intervención directa de la CPU en TODOS los datos. La que deja de intervenir es el DMA.",
        } },

        { pieza: "intr", a: { progreso: 0 }, dur: 0.3 },
        { pieza: "dato", a: { progreso: 0 }, en: "<" },

        { capitulo: "3 · DMA" },
        { pieza: "estado", a: { texto: "CPU: en otra tarea", relleno: "exito" }, dur: 0.4 },
        { pieza: "directo", a: { progreso: 1 }, dur: 1.2 },
        { pieza: "mem", a: { resaltado: 1, color: "texto" }, dur: 0.5 },
        { subtitulo: "El bloque viaja del módulo a la memoria sin pasar por la CPU. Acá sí deja de intervenir en cada dato." },
        { espera: "subtitulo" },
        { pieza: "nota", a: { opacidad: 1, texto: "Las 2 primeras técnicas requieren intervención directa de la CPU en cada dato. La tercera, no. Ése es el corte." } },
        { espera: "subtitulo" },
      ]),
    };
  });
})();
