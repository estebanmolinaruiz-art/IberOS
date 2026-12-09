# SIM-41 / SIM-42 — Robustez geométrica de componentes y falsación

Fecha de ejecución: **7 de diciembre de 2026**. Rama experimental `research/core-association-bridge-20261114`; sin cambios en Core/FULL3406/C594/C474/C539/C541. Coste adicional 0 €.

## Fuente y prevención de fugas
Las dos figuras originales de Moleta del Remei (foto fig. 4 y dibujo fig. 5), recuperadas de la publicación de Ferrer i Jané et al. (2008) mediante `segment34_moleta_roi.py`, sin exportar láminas al repositorio. Hash del PDF original: `2965fd62b2a040aa99bb5428bbe8018fba56ebfb201b35034e93a2c38b292e22`. Identificadores SHA-256 de las imágenes registradas en los informes generados.

**No se ha proporcionado el inventario editorial de 21 restos ni sus posibles lecturas a los detectores.** No es una prueba de desciframiento, reconocimiento ni independencia interyacimientos.

## SIM-41: ensayos controlados
[GitHub Actions #47872713796 — SUCCESS](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47872713796). 7 tipos de perturbación × 12 repeticiones × 2 figuras = **168 ensayos**. Semilla `410526`. Referencia: componentes conexas de binarización Otsu en la misma figura. Prueba: cajas coincidentes bajo emparejamiento uno a uno e IoU ≥ 0,5. Nulo: permutación espacial aleatoria conservando tamaños y números de cajas, *no* referencia paleográfica.

El script SIM-41 detectó **68 componentes base en fotografía y 120 en dibujo** (la diferencia de 119 respecto a GOLDSET-40 procede de condiciones de filtrado ligeramente distintas; NO son nuevas letras). Recuperación media:

| Perturbación | Foto | Dibujo |
|---|---:|---:|
| Contraste −20% | 83,58% | 99,51% |
| Contraste +20% | 89,71% | 93,40% |
| Ruido gaussian σ8 | 66,67% | 96,67% |
| Oclusión sintética 1% | 78,80% | 95,76% |
| Oclusión sintética 3% | 73,53% | 90,62% |
| Rotación +1° (sin compensación) | 7,23% | 52,29% |
| Rotación −1° (sin compensación) | 6,00% | 51,81% |

Los 168 ensayos superaron el control nulo de ubicación en la comparación observada frente a aleatorización, lo cual **no demuestra existencia de 168 observaciones arqueológicas independientes** ni de verdaderos grafemas. Los resultados se refieren a persistencia geométrica de componentes, parte de los cuales pueden ser fondo, fisuras o signos parciales.

## SIM-42: corrección del confusor de rotación
[GitHub Actions #47872936042 — SUCCESS](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47872936042). 2 figuras × 2 rotaciones × 12 repeticiones = **48 controles adicionales**. Se usa el ángulo conocido del simulador para invertir las coordenadas de las cajas detectadas. **No se ha inferido el ángulo automáticamente a partir de la imagen.**

| Figura | Ángulo | Recuperación sin corregir | Con inversión conocida |
|---|---:|---:|---:|
| Foto | −1° | 6,86% | 69,12% |
| Foto | +1° | 6,86% | 63,85% |
| Dibujo | −1° | 51,67% | 92,29% |
| Dibujo | +1° | 52,29% | 90,83% |

**Interpretación:** el gran descenso de SIM-41 ante pequeñas rotaciones mezclaba cambios topológicos y mero desplazamiento de cajas. Corregir el cambio de coordenadas recupera muchas coincidencias; quedan pérdidas (mayores en fotografía), que deben auditarse con deformaciones y controles geométricos. La inflación de cajas rectangulares al invertir una rotación afecta también las métricas.

## Dictamen y puertas siguientes
- **Confirmado técnicamente:** pipeline reproducible, estabilidad de componentes ante varias perturbaciones, efecto del registro geométrico.
- **No confirmado:** identificación de uno solo de los 21 restos como signo completo por observación independiente, correspondencia signo-foto-dibujo, validez interyacimientos, función logográfica/fonética o traducción.
- **Acción necesaria:** definir ROI semánticamente ciegas pero verificadas en ambas imágenes, anotar por observadores independientes los signos completos y daños, probar estimación de orientación sin ángulo conocido, repetir la evaluación con fuente held-out ajena a Moleta.

Ningún dato sintético se etiqueta como test arqueológico. Ningún ajuste se fusiona al Core. Entregables: `simulate41.py`, `simulate41_main.py`, `simulate42_rotation.py`; artefactos de Actions con informes y ensayos CSV (sin reproducción de las láminas).
