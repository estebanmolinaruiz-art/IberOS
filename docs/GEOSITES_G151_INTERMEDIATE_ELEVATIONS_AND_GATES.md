# GeoSites G-151 — Nuevas cotas y control de viabilidad del transporte

Fecha 2026-12-10; coste adicional 0 EUR.

## Base inspeccionada
En el almacenamiento disponible se abrieron los archivos G149/G150 reales: rutas GeoJSON, CSV de elevaciones, comparación y código. Los trazados G149 son líneas **sintéticas** en EPSG:25830 (puntos de partida y llegada son referencias BIC y termas, no puertas); tienen 13.002,787m para el norte y 13.286,331m para el sur. La comprobación de G150 emplea 11 puntos únicos en EUDEM25m y SRTM30m. No hay un raster MDT02 2m georreferenciado ni paleoterreno ibérico verificado en esos archivos.

## Nuevas mediciones externas G151
Consultas originales a OpenTopoData, modelo EUROPEO **EUDEM25m**, diciembre 2026, coordenadas WGS84:
- Vértice intermedio del trazado sintético NORTE (38.199769, -0.567198): elevación **5.115236759m**, moderna.
- Vértice intermedio SUR (38.196722, -0.567985): elevación **1.020583630m**, moderna.

En esos dos puntos, la diferencia topográfica moderna es **4.094653129 m** (no demuestra mismo kilometraje ni una pendiente diferencial homogénea). No es un valor de paleocosta ni una altura de camino antiguo.

URL de evidencia:
https://api.opentopodata.org/v1/eudem25m?locations=38.199769,-0.567198
https://api.opentopodata.org/v1/eudem25m?locations=38.196722,-0.567985

Se intentó muestrear 35 ubicaciones por ruta (~400m de separación): la lectura automatizada masiva fue intermitente y no devolvió datos completos verificables. Por ello **G151 NO afirma haber muestreado 70 posiciones ni extraído un MDT continuo**, y no se modifica el trazado para aprovechar cotas aisladas. Los datos modernos no son terreno emergido 430–350 a. C.

## Validación reproducible
El paquete local G151 contiene script con importación de CSV G150, las dos nuevas lecturas, conversiones WGS84 a ETRS89 UTM 30, CSV con procedencia, JSON, gráfico PNG, README de limitaciones y **8 pruebas locales superadas**. Ningún código o mapa se fusiona con el Core epigráfico. El contenido geográfico sigue como hipótesis de estudio y los sectores no fechados quedan indeterminados.

## Próxima prueba material
Obtener el MDT real georreferenciado, densificar con un perfil por segmentos <=25m, comparar pendientes y lineamientos de barrancos; contrastar estratos fechados 430–350 a. C. y cruzar el foso de La Picola con evidencia independiente. Hasta entonces no proclamar carretera de mercancías identificada ni intervalo de viaje histórico.
