# ROI-51 · Plomo ibérico · signo marcado por el usuario

Fecha 2026-12-07. [GitHub Actions #47892648229](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47892648229): **SUCCESS**. [Comparaciones e imágenes reales](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47892648229/artifacts/16093120741) (7 días).

**Entrada fijada por el investigador:** signo rodeado en amarillo en la segunda línea del fragmento izquierdo de un plomo ibérico aportado al chat. El fragmento se ha recortado desde la fotografía sin resaltar, no desde el dibujo de la marca. Caja de trabajo en el zoom original `IBEROS_ROI01_original_sin_pintura_5x.png`: (175, 162)-(315, 460), aún con riesgo de incluir trazos vecinos y ruido superficial. Segmentación aproximada automatizada: diferencia con fondo medianBlur 31, suavizado 3 px, umbral 32; filtro de islas, manteniendo proporciones; el mapa es una **máscara candidata de píxeles**, no un calco paleográfico aprobado.

**Referencias:** 286 códigos renderizados del signario original Cathalaunia, fuente SHA-256 `e813586103914b8fc610f0de404a2a380f1f75190611acf065f2c1cf1f8f3233`. Tres máscaras de ruido × dos orientaciones × 286 = **1.716** puntuaciones geométricas. Se conserva ranking completo y cinco paneles de superposición en el artefacto.

| Orden | Código Unicode | Variante | Clase catalográfica | Similaridad geométrica media |
|---|---:|---|---|---:|
| 1 | 340 | ko? | AMBIGUOUS | 63,19% |
| 2 | 202 | s10/sB9 | AMBIGUOUS | 63,07% |
| 3 | 191 | e6 | SINGLE_LABEL_CANDIDATE | 62,86% |
| 4 | 351 | ta? | AMBIGUOUS | 62,71% |
| 5 | 175 | s10/SB10 | AMBIGUOUS | 62,41% |

**Conclusión del test:** diferencia primer-segundo = 0,12 puntos porcentuales, sin discriminación. Los porcentajes no están calibrados como probabilidad, y la segmentación recoge ruido y posiblemente trazos de signos contiguos. **No se asigna lectura fonética, logográfica ni semántica.** Hacen falta una delimitación paleográfica del signo entero y otra fotografía/calco de mejor resolución para eliminar las ambigüedades. No modificar Core, FULL3406 ni protecciones C594/C474/C539/C541. Coste adicional 0 €.
