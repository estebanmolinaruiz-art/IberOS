# IberOS — FULL3406 + Folch 2024 + Write, fase de extracción y cotejo (2026-12-09)

**Estado:** investigación documental exploratoria; ningún significado validado. **Coste:** 0 €. No se cambian C594/C474/C539/C541, FULL3406 canónico, Core, particiones ni motor Write.

## 1. Corpus Folch, lectura real de Google Drive

Fuente: [IberOS · Corpus Folch–Jiménez Huertas · febrero 2024](https://docs.google.com/spreadsheets/d/19ct13SfIqjaUCFzJaROmwGdTIf92vSqvoHoNAAk8bs4/edit), hoja `text`, 4.509 filas de cuadrícula y 17 columnas. Se consultó por lotes el rango A1:F4509.

- Filas con referencia y lectura codificada presentes: **3.373**.
- Filas no vacías entre referencia y contenido: **4.507**; no equivalen a 4.507 inscripciones físicas.
- **34** filas de la extracción tienen al menos un objeto candidato del índice previo `crosswalk_initial_v1.csv` por número de fila. Estas coincidencias son referencias **no verificadas signo por signo**.
- La codificación preservada es la de la tipografía Huertas, NO la transcripción Unicode normalizada. Solo tres caracteres tienen correspondencias aisladas documentadas en `folch_font_to_iberos_sign.csv`; no se ha intentado decodificación masiva.
- Resultado público de staging: [`data/review/folch2024_all_referenced_rows_encoded_staging_20261209.csv`](../data/review/folch2024_all_referenced_rows_encoded_staging_20261209.csv), 3.373 filas; no apto para enseñar grafemas históricos sin fuente.

No se examinaron en esta fase marcas tipográficas individuales de cada celda ni toda la hoja `cadenes`; falta el cotejo material y la reconciliación de alias físicos.

## 2. FULL3406: una copia accesible en archivos de proyecto, pero discrepante

Se localizó y copió únicamente para inspección read-only un archivo llamado `IberOS_LEAK_SAFE_v3_4_9_FULL3406.json` (material original disponible en archivos del proyecto, no incorporado a GitHub).

- Longitud del archivo inspeccionado: **4.080.919 bytes**.
- SHA-256 calculado: **6f8e50b78ece971b462f18f268737ccb2feeb608f7442eb9acee413973227bfd**.
- SHA-256 de la versión **distinta documentada en el respaldo** [LEGACY_FULL3406_RECOVERY_2026-11-03](LEGACY_FULL3406_RECOVERY_2026-11-03.md): **3cf66a5e9abbec2a8a356be3432d507da0d967d3310ffdeb3dc22878055d13a4** (4.081.128 bytes).
- Ambas presentan 3.406 registros, pero **no son byte-idénticas**. La copia inspeccionada declara TRAIN **2381**, VAL **344**, HOLD **622**, EXCLUDED **59**, con **1801** unidades de dependencia no excluidas. El informe del otro respaldo declara TRAIN **2378**, VAL **346**, HOLD **623**, EXCLUDED **59**, y **1799** grupos no excluidos.
- **CRITICAL / SNAPSHOT_IDENTITY_CONFLICT:** no mezclar los splits entre versiones; no promover ni usar HOLD como gold de validación mientras no se concilie la genealogía y procedencia de ambas copias. Este análisis no modifica ningún original.

## 3. Matching signario provisional dentro de TRAIN

Para **solo TRAIN del snapshot discrepante**, se buscaron secuencias de valores convencionales con reglas explícitas de frontera de token para KA, KU, BI, BAN, SALIR, KUTUR, EKIAR y BAIDES. La posible equivalencia entre `signature` y la lectura gráfica NO fue corroborada signo por signo.

| Patrón | Ocurrencias candidatas | Grupos de dependencia distintos |
| --- | ---: | ---: |
| KA | 505 | 241 |
| KU | 230 | 135 |
| BI | 287 | 160 |
| BAN | 166 | 104 |
| SALIR | 27 | 19 |
| KUTUR | 22 | 16 |
| EKIAR | 17 | 16 |
| BAIDES | 4 | 2 |

En total, **702 entradas TRAIN** y **480 grupos TRAIN** contienen al menos un patrón candidato. Una entrada con varios patrones puede aparecer en varias familias. Son conteos de posibles secuencias, **no evidencias semánticas ni 480 piezas físicas confirmadas**.

El CSV completo de ocurrencias TRAIN y el JSON de integridad se entregan por separado como artefactos descargables de esta ejecución; no se incorporan indiscriminadamente al repositorio público mientras la procedencia y split conflictivos no se resuelvan.

## 4. Diferencia entre el Core y Write

El Core curado contiene **38 objetos**; Write público contiene **8 claves funcionales/nominales** en `site/write/data/write-rules.json`, no un diccionario epigráfico completo. La base `site/data/form-witnesses-v1.json` documenta formas editoriales en solo cinco objetos. La comparación estructural previa está en [`IBEROS_CORE_WRITE_CORPUS_COMPARISON_20261207.md`](IBEROS_CORE_WRITE_CORPUS_COMPARISON_20261207.md).

No se puede calcular tasa de traducción o exactitud lingüística del ibérico a partir de coincidencias de etiqueta, substring ni representaciones fonográficas modernas de Write.

## 5. Cola siguiente (sin repetir ni abrir HOLD)

1. **Conciliar la identidad de las dos copias FULL3406**: hashes, 209 bytes de diferencia, registros afectados, transiciones de split y cambios en dependencia; adjudicar una fuente canónica sin sobrescribir la original.
2. **Resolver codificación Huertas** con trazados y fuentes autorizadas: no trasladar a Unicode glifos ambiguos; preservar marcas y disyunciones editoriales de Drive.
3. **Vincular TRAIN por `start_row` y `catalog_id`** contra la extracción Folch, confirmar que los ID corresponden a la misma pieza y a la misma cara; poner en cuarentena los 34 enlaces del índice anterior hasta inspección.
4. **Cotejar por imagen** SALIR, KUTUR, BAIDES y EKIAR, examinando grafemas y segmentación con independencia editorial.
5. **Formalizar predicciones y registrar antes del gold** sobre una pieza realmente no expuesta, manteniendo intactos los HOLD. No presentar patrones TRAIN como evidencia predictiva.

**Conclusión:** ingestión de referencia Folch y análisis de TRAIN realizados; validación lingüística **pendiente**. La discrepancia material entre copias FULL3406 es un bloqueo científico/técnico que debe resolverse antes de extender resultados a particiones históricas.
