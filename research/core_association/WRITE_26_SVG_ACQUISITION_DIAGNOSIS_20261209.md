# IberOS Write — diagnóstico de las 26 fuentes gráficas SVG

Fecha 2026-12-09. Verificación a partir del manifiesto real de ATLAS-49 ([artifact #16089000418](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47882284800/artifacts/16089000418)).

**No son 25 SVG inexistentes.** El manifiesto de esa ejecución muestra:
- 1 SVG descargado y renderizado: `NE Iberian a2a.svg`, licencia CC0 según metadatos de Wikimedia.
- 24 fuentes fallidas por **HTTP 429 Too Many Requests** (limitación del servicio; presencia/ausencia de los SVG no resuelta).
- 1 nombre de archivo sin resultado por la API en esa ejecución: `NE Iberian l1.svg` (`Missing file on Commons`), que debe cotejarse con los nombres exactos del repositorio Commons antes de declararlo inexistente.

El código `fetch_write_svgs.py` consulta Wikimedia Commons API por cada archivo y descargaba los archivos consecutivamente. No se debe cambiar la forma editorial por una inventada ni suplantar su imagen con un nombre de sonido parecido.

La página de Wikimedia Commons de `NE Iberian a2a.svg` confirma la existencia de ese recurso con licencia CC0 [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NE_Iberian_a2a.svg). La categoría de letras paleohispánicas incluye otras grafías [Iberian letters](https://commons.wikimedia.org/wiki/Category:Iberian_letters). El acceso debe recuperarse con descarga de fuentes a baja frecuencia y sin superar la cuota del proveedor, controles de licencia individuales y equivalencia gráfica explícita.

**Implicación científica:** REVERSE-53/55 han utilizado variantes renderizadas de Cathalaunia, agrupadas por etiquetas de valores coincidentes con Write; ese enfoque permite generar hipótesis, pero **NO equivale a haber comparado 26 SVG precisos de Write**. No promover estas asociaciones al Core. La consulta del proyecto Hesperia [BDH](https://hesperia.ucm.es/) y la nueva pieza Xàbia/CIRNE [publicación científica](https://aespa.revistas.csic.es/index.php/aespa/article/download/619/689) son vías para ampliar la evidencia primaria, no etiquetas epigráficas verificadas automáticamente.
