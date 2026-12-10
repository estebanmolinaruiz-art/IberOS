# GeoSites G-150 — Auditoría real del relieve para itinerarios de carga
Fecha: 2026-12-07. **Coste 0 €**, Core intacto.

## Fuentes adicionales y datos observados
Consultados de verdad **EUDEM25m** y **SRTM30m** por OpenTopoData para **11 vértices distintos** de los trazados sintéticos G149:
https://api.opentopodata.org/v1/eudem25m ; https://api.opentopodata.org/v1/srtm30m .
Se verificó documentalmente el MDT02 2m del CNIG-IGN disponible gratuitamente: https://centrodedescargas.cnig.es/CentroDescargas/modelos-digitales-elevaciones . No se logró descargar ni muestrear su raster en esta ejecución: **no fingir tener MDT continuo**.

**Elevaciones europeas modernas (m), siete vértices por trazado:**
- Norte: [4.899, 6.058, 15.411, 14.492, 39.124, 52.142, 54.282].
- Sur: [4.899, 6.058, 5.914, 0.000, 13.966, 36.664, 54.282].
SRTM30m confirma aprox. y reproduce la cota 0m en el vértice meridional de prueba; cota 0 NO demuestra agua o paleolaguna.

**Longitud por vértices G149:** Norte 13002.787m y sur 13286.331m, frente a recta entre puntos de REFERENCIA (no puertas) 12252.154m. Solo entre puntos conocidos: ascenso norte **>=50.303m**, sur **>=55.442m**. El gradiente máximo entre vértices es 1.171% en ambos: NO es pendiente real máxima porque no se han muestreado los tramos entre puntos.

## Crucial: distancias a sondeos originales
Celdas MGRS 100×100 m con datum sin confirmar, distancias provisionales de boceto a cuadrícula:
| Sondeo | Norte m | Sur m |
|---|---:|---:|
| Picola 2003 | 0 | 0 |
| Mórtoles 2003 | 1927.6 | 841.0 |
| Pinet 2003 | 5117.1 | 2418.7 |
| Pinet 2010 (coordenada conflictiva) | 5976.9 | 3337.7 |
| Salinas 2003 | 5504.6 | 3155.3 |
| Fondo 2003 | 5962.9 | 5185.6 |
| Riegos 2003, EN CUARENTENA | 82081.4 | 82081.4 |

La ruta sur está MÁS CERCA de los sondeos Mórtoles/Pinet/Salinas, pero la cronología de esas capas no demuestra transitabilidad en 430–350 a.C. El norte evita en su conjunto de vértices el punto de cota moderna 0, pero carece de muestreo topográfico continuo y paleogeografía fechada. **No se ha demostrado mejor camino histórico**.

## Entregables y gates
Paquete local G150: scripts Python de geometría, test de raster que **se abstiene** si no hay georreferenciación válida, tablas de distancias, 11 elevaciones duales, gráficos y CSV. **20 pruebas locales superadas**. Ningún polígono GIS de las clases «emergido» ni «agua» se admite para 430–350 a.C. a partir de cotas contemporáneas. Próxima necesidad: MDT02 real, ortofoto, muestreo continuo y facies del periodo objetivo.

Este expediente está solo en rama experimental. No modificar Core, no fusionar main, no afirmar una calzada descubierta.