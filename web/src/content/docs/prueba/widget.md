---
title: Prueba en .md
---


Prueba de los tres puntos que pueden romper la migración.

## 1. Admonición

:::caution[Las 2 formas de almacenamiento son incompatibles entre sí]
Es la frase textual de la filmina.
:::

## 2. Cita al pie, que es HTML crudo con `class`

<p class="fuentes">Fuente: <code>Teorías/Arq Clase1 Repaso OC.pdf</code>, fil. 63–66.</p>

## 3. El widget, con su JSON embebido

<div class="pract pract--inline" data-tipo="opciones" data-datos="in-INL-VN-00"></div>
<script type="application/json" id="in-INL-VN-00">{"items":[{"id":"INL-VN-00","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"En el ciclo de CAPTACIÓN, ¿en qué momento se incrementa el PC?","opciones":[{"texto":"Al final del ciclo de ejecución, una vez resuelta la instrucción.","explicacion":"Se incrementa dentro de la CAPTACIÓN, antes de ejecutar. Por eso un salto tiene que PISAR el PC ya incrementado."},{"texto":"Después de cargar la instrucción en el IR y antes de decodificarla.","explicacion":"Correcto. El orden es: PC al bus de direcciones, leer la instrucción al IR, incrementar el PC, y recién ahí decodificar."},{"texto":"Antes de enviar el PC al bus de direcciones.","explicacion":"Si se incrementara antes, se captaría la instrucción equivocada: se enviaría al bus una dirección adelantada."},{"texto":"No se incrementa: la UC calcula cada dirección desde cero.","explicacion":"El PC es justamente el registro que lleva la cuenta; incrementarlo es lo que hace secuencial al programa."}],"correctas":[1],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 64."},{"id":"INL-VN-00","tema":"von-neumann-y-pila","tema_nombre":"Von Neumann y pila","consigna":"¿Cuáles de estas son acciones posibles del ciclo de EJECUCIÓN?","opciones":[{"texto":"Transferencia de datos entre CPU y memoria.","explicacion":"Correcto: son las acciones procesador–memoria."},{"texto":"Operaciones aritméticas o lógicas con los datos.","explicacion":"Correcto: son las acciones de procesamiento de datos."},{"texto":"Leer la instrucción desde memoria y cargarla en el IR.","explicacion":"Eso pertenece al ciclo de CAPTACIÓN, no al de ejecución."},{"texto":"Alteración de la secuencia de ejecución, como un salto a subrutina.","explicacion":"Correcto: son las acciones de control."}],"correctas":[0,1,3],"fuente":"Teorías/Arq Clase1 Repaso OC.pdf, fil. 65."}],"temas":[]}</script>
