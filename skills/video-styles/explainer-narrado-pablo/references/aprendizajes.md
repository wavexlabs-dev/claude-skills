# Aprendizajes del piloto Riemann (v1 → v3, 21–22 nov 2026)

## Lo que Pablo dijo
- v2 (100 % tipografía B2, un titular por escena, cortinas): "no presentaste un mal resultado, pero… es muy diferente" a SaaSFlash. Pidió **b-roll, footage, cuts, imágenes** y verlo "frame por frame".
- Footage de internet: elegió la opción más agresiva (clips de YouTube, memes, capturas) porque **era una prueba de flujo, no para publicar**. Para algo público, volver a preguntar.
- v3: "mejoró bastante".

## Qué cambió de v2 a v3 y funcionó
| v2 (rechazada) | v3 |
|---|---|
| Un titular por escena que repetía la voz | 6–8 momentos de texto: números y una idea (167, Riemann, 17 000 000, siempre, 1859, ¿o de Claude?) |
| Formas abstractas | Footage (3Blue1Brown), nota original del autor, comunicado de Lean, código real de Mathlib, paper de 1859 escaneado |
| Cortinas de 0.36 s | Objetos que se transforman: tarjeta que se encoge y se va, nube de fichas que se ordena en recta, documento que se va al fondo cuando entra el siguiente |
| Subtítulo en píldora de 2–3 palabras | Una palabra, 36 px, caja Ink |
| Marco "Pablo / Paredes_" | Sin marco (la referencia no lo usa) |

## Errores que costaron una vuelta
- **Dato falso por fuente secundaria**: el guion decía "175 mil archivos" (de un blog). El comunicado primario dice 17 millones de líneas. Se regeneró la voz (1,143 créditos). → Verificar contra la fuente primaria **antes** de generar la voz.
- **Logo ajeno en el primer cuadro**: el clip empezaba en el logo de 3Blue1Brown. Revisar el cuadro 0 de cada clip.
- **Títulos recortados del video fuente** en el borde ("…tion"). Al recortar 16:9 → 9:16, hacer punch-in y subir para sacar los títulos.
- **Cara que habla con otra voz**: un youtuber con la boca moviéndose sobre la narración confunde (el crítico creyó que era Pablo). Cuadro congelado + globo.
- **Reacción sin sentido** (v3 → v3.1): un youtuber desconocido congelado con globo «¡¿QUÉ?!» en «Y aquí está lo grande». Pablo: "no se entiende por qué o para qué aparece, no dice nada". → Un meme **reconocible** que ilustre la frase, recortado o etiquetado, y que conecte con la escena siguiente. En v3.1: Confused Math Lady en «muchos matemáticos escribieron», con etiquetas «si Riemann ⇒» y el chip «matemáticos esperando a Riemann»; luego se encoge y se vuelve el muro de tarjetas. «Lo grande» pasó a ser los cuatro verificadores juntándose en un ✓ gigante.
- **Final con fundido a negro**: mata el loop. Sostener la última frase y cortar.
- **Etiqueta borrosa**: un `opacity` puesto después de la animación pisó el valor. Componer opacidades multiplicando.
- **Zoom que corta el encabezado del documento**: al acercar, mantener el margen izquierdo en cuadro.
- **Subtítulo sobre el texto del documento**: bajarlo a y=1700 en escenas de documento.

## Lo que la referencia hace y aún no logramos
- ~65 % footage real; la v3 tuvo ~15 %. La nube de números y la pantalla de código deberían tener footage de ambiente detrás o en lugar.
- Casi cero cortes secos. Ideas: el comunicado se encoge en una ficha numerada; la banda naranja de la gráfica se vuelve la línea crítica; una línea de código se expande en las tarjetas.
- Un momento de humor/reacción con imagen propia o meme reconocible.

## Reglas de Pablo que aplican (de sus otros estilos)
- Siempre 1.2x; ~0.2 s entre frases; nunca inventar números; cotizar antes de generar; subtítulos desde la V1; verificador + crítico ciego antes de mostrar; entregar en la carpeta local; no poner "Recreación hecha con IA".
