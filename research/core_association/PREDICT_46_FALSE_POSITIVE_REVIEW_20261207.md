# PREDICT-46 — Prueba de falsos positivos de predicciones gráficas

Fecha: 2026-12-07. Run verificable: [GitHub Actions #47876939614](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47876939614), **SUCCESS**.

Se han regenerado y congelado mediante JSON 188 rankings de MATCH-45, con signario Cathalaunia original `iber.ttf` (248 variantes comparadas; SHA-256 `e813586103914b8fc610f0de404a2a380f1f75190611acf065f2c1cf1f8f3233`) y figuras originales de Moleta (SEGMENT-34). Todas las predicciones conservan el código del componente, su caja, el mejor candidato y su orientación, porcentaje geométrico y diferencia sobre el segundo mejor. El registro no usa lecturas editoriales para generar las predicciones; no se consulta el GOLDSET-39 como verdad visual.

## Resultado
Seis componentes superaron el umbral heurístico anterior de **90% de semejanza** y **8 puntos de margen**; todos señalaban la variante tipográfica `ba1` (uno por reflexión). Un control geométrico posterior, **no preinscrito antes de ver MATCH-45**, señaló los seis como formas **no diagnósticas**, ya que TODOS consisten en dos extremos y cero bifurcaciones, con proporción alto/ancho de 10 a 20,5 y linealidad PCA >0,99. Son bastones estrechos/verticales aislados: podrían ser componentes parciales de signos completos o marcas ajenas; el análisis automático no puede acreditarlos como `ba1`.

| ID | Caja en figura 5 (x0,y0,x1,y1) | Parecido `ba1` | Margen | Razón de abstención |
|---|---|---:|---:|---|
| MOL45-F5-C0067 | 104,303,106,323 | 96,75% | 12,76 pp | trazo lineal aislado |
| MOL45-F5-C0081 | 504,391,506,417 | 97,03% | 19,64 pp | trazo lineal aislado; variante reflejada |
| MOL45-F5-C0123 | 104,550,106,591 | 96,36% | 11,22 pp | trazo lineal aislado |
| MOL45-F5-C0124 | 253,551,255,591 | 97,49% | 12,18 pp | trazo lineal aislado |
| MOL45-F5-C0125 | 340,551,342,592 | 97,49% | 12,27 pp | trazo lineal aislado |
| MOL45-F5-C0126 | 504,554,506,591 | 96,36% | 11,22 pp | trazo lineal aislado |

**Cifras:** 188 predicciones gráficas guardadas, 6 por encima del umbral bruto, **6 sospechosas por degeneración de trazo**, 0 coincidencias complejas por encima de ese umbral, **0 signos completos validados**, **0 valores fonéticos confirmados**. Este control posterior sirve para diagnosticar falsos positivos plausibles, no para calcular especificidad ni precisión científica sin etiquetas independientes. No se ha comprobado si las seis cajas corresponden a un renglón escrito, ni que cada caja sea un signo entero.

## Artefactos reproducibles
[Predicciones congeladas](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47876939614/artifacts/16086000596): `frozen_predictions.json`, `review_queue.csv`, `report.json`. Programa: `research/core_association/predict46_falsification.py`.

**Siguiente ensayo con valor científico:** inspeccionar las seis cajas SOBRE el dibujo completo, delimitar primero los tres renglones en dos zonas, agrupar trazos completos por geometría/topología enmascarando la lectura editorial y comparar después las referencias fonéticas. Necesita controles negativos de roturas y trazos extraepigráficos y al menos una nueva pieza sin usar para ajustar el método. Una simulación por sí sola no certifica el desciframiento.

No se altera el Core, FULL3406 ni C594/C474/C539/C541. Coste adicional 0 €.
