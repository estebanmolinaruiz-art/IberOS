# IberOS — reauditoría de patrones de FULL3406 frente a Write (10-12-2026)

**Carácter:** auditoría computacional de un snapshot alternativo; NO prueba de significado ni promoción al Core. Coste adicional 0 €. No se abrieron firmas de HOLD/VAL para aprendizaje. El snapshot usado no es byte-idéntico al respaldo canónico descrito.

## Fuentes y controles

- Archivo de proyecto: `IberOS_LEAK_SAFE_v3_4_9_FULL3406.json`; 4.080.919 bytes; SHA256 `6f8e50b78ece971b462f18f268737ccb2feeb608f7442eb9acee413973227bfd`.
- SHA256 del respaldo distinto declarado en `LEGACY_FULL3406_RECOVERY_2026-11-03.md`: `3cf66a5e9abbec2a8a356be3432d507da0d967d3310ffdeb3dc22878055d13a4`. Sin el binario de esta segunda variante no puede hacerse diff por UID.
- Particiones del snapshot inspeccionado: TRAIN 2381, VAL 344, HOLD 622, EXCLUDED 59; 3406 UID únicos.
- Se cotejaron las 1258 filas de `full3406_train_write_candidate_occurrences_20261209.csv` contra el JSON original. **0 UID ausentes, 0 filas no TRAIN, 0 discordancias entre firma almacenada y original.** Esto solo certifica procedencia de las coincidencias, no lectura paleográfica.

## Desglose exacto del índice de ocurrencias de TRAIN

| Patrón exploratorio | Ocurrencias | UID distintos | Grupos de dependencia |
| --- | ---: | ---: | ---: |
| KA | 505 | 326 | 241 |
| KU | 230 | 184 | 135 |
| BI | 287 | 222 | 160 |
| BAN | 166 | 138 | 104 |
| SALIR | 27 | 23 | 19 |
| KUTUR | 22 | 17 | 16 |
| EKIAR | 17 | 16 | 16 |
| BAIDES | 4 | 2 | 2 |

Totales sin duplicación: 702 UID TRAIN y 480 grupos contienen al menos una coincidencia. Las coincidencias no son necesariamente palabras: KUTUR incluye `KU-TU`, `KU-TU-R` y `KU-TU-R1`; EKIAR incluye `E-KI-A-R` y `E-KI-A-R1`; SALIR incluye `S1-A-L-I-R` y `S1-A-L-I-R1`; BAIDES contiene la aproximación `BA-I-TE-S`, que **no** debe equipararse automáticamente con `BAIDES`. El valor de `KA`, `KU` o `BI` aislado puede aparecer dentro de una palabra.

## Coincidencia KA + KU y confusión documental

53 grupos de dependencia TRAIN contienen alguna coincidencia KA y alguna KU; en 51 de ellos ambas aparecen al menos en una misma UID. **Pero esta cifra no representa 53 piezas físicas independientes**: 49 grupos son de una sola entrada, 2 de 2–5 entradas y 2 grupos masivos abarcan 48 y 240 entradas respectivamente. Esos dos grupos son agregados que deben auditarse por identidad física; no pueden tratarse como sendas piezas epigráficas ni unirse indiscriminadamente con monedas diferentes.

Ninguno de estos recuentos avala todavía `-ka = salida` / `-ku = entrada`. Falta segmentación nominal, cantidad, contexto y dirección externamente conocida.

## Control de duplicación y cuarentena

Se verificó consistencia literal entre índice previo y firmas guardadas en el mismo snapshot. El resultado **no verifica** que los splits históricos del respaldo alternativo sean científicos ni que la dependencia haya sido correctamente adjudicada en 1801 grupos no excluidos. El conflicto de snapshot continúa como `BLOCKED_CANONICAL_IDENTITY`.

## Próximas acciones de mayor valor

1. Recuperar el binario del respaldo con SHA `3cf66...`, hacer diff por UID/split/dependency, congelar una genealogía canónica.
2. Depurar en primer lugar los dos agregados de KA+KU (240 y 48 entradas), revisando si hay agrupación excesiva de múltiples objetos y sin alterar el snapshot original.
3. En los 49 grupos de una entrada con KA+KU, comprobar el límite de palabra y descartar coincidencias internas; seleccionar manualmente por procedencia física y fotografía.
4. Vincular con Folch fila a fila conservando codificación Huertas y variantes; las 3373 filas extraídas están en `data/review/folch2024_all_referenced_rows_encoded_staging_20261209.csv`.
5. Aplicar SCI-SEM-05 a una tercera pieza verdaderamente independiente, con predicción registrada antes de abrir gold externo.

**Resultado científico semántico añadido: 0.** Resultado técnico reproducible: integridad de 1258 coincidencias TRAIN frente a su propio snapshot, con alertas sobre segmentación y dependencia.
