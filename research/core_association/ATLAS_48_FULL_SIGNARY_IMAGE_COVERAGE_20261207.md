# ATLAS-48 — Comparación completa del signario IberOS frente a imágenes arqueológicas efectivamente recuperables

Fecha: 2026-12-07. GitHub Actions [#47881875254](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47881875254), **SUCCESS**. Código ejecutable: `research/core_association/atlas48_all_signs.py`. Se había ejecutado una primera instancia con código no optimizado, pero el resultado presentado procede de la ejecución exitosa posterior.

## Alcance real y reproducibilidad
Se cotejó el CSV existente `data/review/cathalaunia_signary_candidates_286_v1.csv` con las 286 representaciones tipográficas generadas desde la fuente original Cathalaunia `iber.ttf`, SHA-256 `e813586103914b8fc610f0de404a2a380f1f75190611acf065f2c1cf1f8f3233`. **286 glifos renderizables no implica 286 formas arqueológicas distintas**: el catálogo incluye etiquetas ambiguas, especiales y duplicados potenciales. Se conservaron todos los códigos y su estado `NOT_VERIFIED` como metadatos separados de las comparaciones de geometría.

Se identificaron **3 correspondencias Folch/Huertas** previamente registradas en `data/external/ibers_folch_jimenez_2024/folch_font_to_iberos_sign.csv`. El archivo legado aportado `ibers_febrer_24.xls` está disponible en el entorno de conversación, pero el importador compatible con el procesamiento de hojas no ha podido leer con fidelidad su formato BIFF antiguo y su tipografía especial; **no se atribuyen al Excel signos raster validados** sin una conversión verificable.

Únicas imágenes de inscripciones primarias verificadas y reprocesadas durante esta ejecución: **dos figuras de Moleta del Remei** (fig. 4 fotografía y fig. 5 dibujo, Ferrer i Jané et al. 2008) recuperadas en SEGMENT-34 de PDF original con hash fijado. SHA-256 de las imágenes utilizadas: foto `4465b0d1f45f08b83cc925f7edbfece8f884a3939995c0da334e347c82358b41`, dibujo `902a9bac28b34f08c3e1eebe4876c26850622ca2e83d2923af9994db566e0331`.

Se determinaron **188 componentes conexos**, no 188 signos. Cada uno se cotejó con las **286 formas**, en orientación tal como se ve y reflejada, con un total de **107.536 puntuaciones de comparación**. Se preservaron las mejores cinco correspondencias por componente, el código Unicode, etiqueta editorial y clase de verificación, además del resultado, coordenadas y margen entre primeros.

Se normalizó la escala de cada trazo antes del cómputo de esqueleto, distancia bidireccional, semejanza del contorno con una tolerancia local de un píxel y conteos de extremos/bifurcaciones. La similitud resultante **no es una probabilidad calibrada**; comparaciones especulares son hipótesis geométricas y no cambios paleográficos automáticamente válidos.

La distribución de etiquetas del primer candidato según clase documental fue: **95 AMBIGUOUS, 55 SINGLE_LABEL_CANDIDATE, 34 OTHER_OR_SPECIAL y 4 NEEDS_MANUAL_REVIEW**. Los valores no prueban una sola lectura. Los 286 códigos incluyen variantes ambiguas que antes se excluían (MATCH-45 usaba 248 referencias). No se puede comparar la puntuación con OVERLAY-47 (IoU optimizado) ni con MATCH-45 (otra función de puntuación) como si fueran idénticas.

## Cobertura excluida, sin ocultarla
- Orleyl: Fletcher 1981 original de 159 páginas y paneles de fig. 22/25; el archivo se utilizó previamente, pero **los bytes del PDF o de los 110 recortes anteriores no están montados ni accesibles en esta ejecución**. Su matriz editorial se conserva, no se simula la imagen.
- Serreta I: fotografías A/B y calcos editoriales localizados anteriormente en el PDF de 1992, pero el PDF original no está disponible en esta ejecución.
- Folch `ibers_febrer_24.xls`: corpus documental con caracteres de fuentes específicas; no está visualmente importado como signario de píxeles. Las 3 equivalencias verificadas por fila simple se conservan como metadatos.
- IberOS-Write: 26 ilustraciones SVG de Wikimedia localizadas por nombres en `fetch_write_svgs.py`; requieren lectura de las imágenes y control individual de licencia antes de ser incorporadas a la métrica.
- Archivos WebP/JPEG de portada de la web y modelos 3D simbólicos: se excluyen por no ser necesariamente grafías epigráficas originales.
- Todo material con procedencia o derechos no resueltos queda fuera de paquetes de imágenes redistribuidas.

## Evaluación científica
**0 signos completos de esta ejecución delimitados y adjudicados por revisión independiente. 0 lecturas validadas. 0 descubrimientos semánticos.** Las puntuaciones altas de componentes aislados pueden corresponder a rectas, grietas, daño y líneas del dibujo. No hay porcentaje de exactitud sin etiquetas externas independientes.

Artefactos reproducibles de la ejecución: [ATLAS-48 — rankings y registro](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47881875254/artifacts/16086677922), que contiene `top_five_all_components.json`, `top_five_summary.csv` y `report.json`, sin imágenes ni fuente tipográfica redistribuidas.

Próximas prioridades científicamente necesarias: recuperación del PDF original de Orleyl y Serreta (o sus recortes verificables) a esta ejecución; conversión fiel del .xls con su fuente tipográfica; selección ciega de signos enteros con evidencia foto/dibujo; contraste separado entre tipografía, dibujos de edición y fotografía. No mezclar una pieza física entre entrenamiento y test. No se modifican Core/FULL3406/C594/C474/C539/C541. Coste adicional 0 €.
