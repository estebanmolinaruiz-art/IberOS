# ROI-52 — Segunda comparación del signo marcado: eliminación controlada de ruido
Fecha 2026-12-07. GitHub Actions [#47894359861](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47894359861), **SUCCESS**. Archivo auditado: [ROI-52 con 5 superposiciones y 286 rankings](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47894359861/artifacts/16094540166) (retención 7 días).

**Entrada fijada por el investigador:** símbolo marcado en amarillo, segunda línea del fragmento izquierdo del plomo. Se reutilizó el recorte original sin pintura `IBEROS_ROI01_crop_real.png`, SHA-256 `8e15b64d8cb8b4a5e029f686cb004151d5f0c629c621059bf4261aadcc5a29a6` y la selección x175–315 / y162–460 en el panel previamente generado. **La caja puede contener partes de signos vecinos**, de modo que no constituye aún límite paleográfico certificado.

Se reconstruyeron tres máscaras a partir del mismo recorte fotográfico (sin crear ni dibujar trazos): diferencia entre mediana 25×25 y escala de grises, suavizado gaussiano 3×3, umbrales de diferencia 17,19,25 y filtrado de componentes con área mínima 70,120,160 píxeles. La normalización conserva la relación de aspecto original y las posiciones relativas del recorte. Estas máscaras contienen respectivamente 728,589,433 píxeles activos en una rejilla 96×96. No hay relleno manual de trazos. El filtrado es **posterior al primer ranking y puede eliminar trazos genuinos**; no es prueba prospectiva.

Los 286 códigos del signario Cathalaunia original `iber.ttf` se han cotejado con cada una de las 3 máscaras, en dos orientaciones, total **1.716 comparaciones**. SHA-256 fuente original `e813586103914b8fc610f0de404a2a380f1f75190611acf065f2c1cf1f8f3233`.

| Puesto | Referencia de fuente | Puntuación geométrica media, ROI-52 | ROI-51 previo |
|---|---|---:|---:|
| 1 | `ko?` | 64,87% | 63,19% |
| 2 | `e6` | 64,35% | 62,86% |
| 3 | `s10/sB9` | 64,35% | 63,07% |
| 4 | `koB3` | 64,01% | fuera del top-5 |
| 5 | `s10/SB10` | 63,52% | 62,41% |

Margen primer/segundo **0,52 puntos porcentuales**. `ko?` continúa como primer parecido, pero el grupo de candidatos sigue prácticamente empatado. La referencia `e6` gana con orientación reflejada, que debe tratarse como hipótesis geométrica y no lectura epigráfica.

**Resultado científico:** extracción visual menos contaminada y prueba de estabilidad de preprocesado, no identificación fonética. Los posibles ramales, la intersección central y los trazos inferiores no han sido adjudicados individualmente a un único signo por un especialista. La correspondencia `ko?` es provisional; no hay signo completo verificado, ni lectura independiente y, menos aún, traducción. No se promovió nada al Core y se preservaron FULL3406/C594/C474/C539/C541. Coste adicional 0 €.

**Próxima prueba con valor científico:** inspección de la pieza original a resolución suficiente y delimitación independiente de qué segmentos pertenecen al mismo grafema, antes de usar esa delimitación en otro ranking. Los umbrales posteriores no deben inflarse para buscar más porcentaje.