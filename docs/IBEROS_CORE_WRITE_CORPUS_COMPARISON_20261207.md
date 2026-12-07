# IberOS — comparación de inscripciones, Core y base Write (07-12-2026)

**Ejecución:** cruce de fuentes estructuradas accesibles en GitHub. **Estado:** cotejo documental automático; no cotejo fotográfico signo por signo ni validación semántica. **Presupuesto:** 0 €. No se modifican C594/C474/C539/C541, FULL3406, splits ni reglas de Write.

## Fuentes efectivamente inspeccionadas

- `data/curated/iberos_curated_objects_v1.jsonl` — 38 objetos curados, 20 INCLUDE, 9 CONTROL_ONLY, 4 EXCLUDED_CONTROL, 5 CONDITIONAL.
- `site/data/form-witnesses-v1.json` — 5 objetos con formas editoriales explícitas; todas NO adjudicadas gráficamente de manera independiente.
- `site/write/data/write-rules.json` — **8 claves funcionales / nominales de Write**: BASTUBAR, ER, KA_KE, KU, ROK, UTUR_KUTUR, SALIR, BI_D_EI_V_AN; estas claves NO son ocho traducciones léxicas confirmadas.
- `site/write/iberos-write-v07.mjs` — solo reconstruye ciertas frases pasivas completas de transferencia documental; para otras entradas se abstiene en semántica y puede mostrar fallback fonográfico moderno.
- `site/data/subentries-v1.json` — 37 subentradas documentales sobre 6 objetos; NO 37 objetos nuevos.
- `data/external/ibers_folch_jimenez_2024/crosswalk_initial_v1.csv` — concordancias documentales Folch: algunas seguras por código, otras candidatos o irresueltas.
- `site/write/status.json` — anuncia `WRITE-GRAMMAR v0.3-web.4`, mientras el archivo de reglas anuncia `v0.3-web.7`: **desalineación de metadatos de versión, pendiente de auditar**.
- `data/review/iberos_cldf_lexical_crosswalk_20261207.csv` — 64 formas de un repertorio externo de propuestas, no gold. El cruce previo identificó 12 coincidencias documentales con familias/referencias; 52 formas sin correspondencia en el registro curado consultado.

## Resultados de este cruce — 38 objetos

| Indicador | Conteo | Alcance |
| --- | ---: | --- |
| Objetos curados cruzados | **38/38** | universo público `iberos_curated_objects_v1.jsonl` |
| Objetos con solapamiento de etiquetas de familia Write | **8** | categorías, NO lectura literal de sufijos en las piezas |
| Objetos con formas editoriales `reported_form` indexadas | **5** | 5 ocurrencias listadas, NO exhaustividad de cada texto |
| Objetos con testimonio no indexado en ese subset | **33** | desconocido, NO ausencia de palabra |
| Subentradas contadas | **37** | 6 objetos; no ampliar PHYS_ID |
| Concordancias Folch exactas | **7** | MATCH_STATUS `EXACT`, requieren lectura y trazabilidad |
| Concordancia Folch exacta parcial | **1** | MATCH_STATUS `EXACT_PARTIAL` |
| Concordancias Folch sin resolver | **14** | `UNRESOLVED` en la tabla de 38 |
| Total de traducciones nuevas validadas | **0** | ningún resultado de esta operación supera gates externos |

El resto de 16 concordancias Folch se distribuye entre PROBABLE_FAMILY (1), CANDIDATE_SET (5), PROBABLE (5), CANDIDATE (2), MULTIPLE_EDITION (2), PROBABLE_PARTIAL (1). **Una coincidencia de referencia no confirma cotejo de signos.**

## Pruebas puntuales de discrepancia, independencia y no extrapolación

1. **Caminreal (IBR-MUS-0001):** `ekiar` es forma editorial reportada. Write NO incorpora `EKIAR` como regla de traducción en `known_lexemes`; el repertorio léxico externo sí propone «hacer» (hipótesis). Es una **brecha de cobertura semántica de Write**, NO prueba de que haya que insertar esa traducción.
2. **Andelo (IBR-MUS-0002):** forma reportada `ekien`; `ekiar` aparece únicamente como `formal_comparison_only`. **Prohibido atribuir a Andelo un `ekiar` literalmente observado.** Las glosas propuestas para `ekiar` no pueden extenderse a `ekien` por parecido.
3. **Tivissa (IBR-PLM-0002):** `śalir` reportado y familia SALIR; Write propone dominio económico cuantificable, no la traducción literal «plata». La misma pieza aparece asociada también a ROK por etiquetas; no permite atribuir direcciones de transferencia sin gold externo.
4. **Villares V (IBR-PLM-0005):** `śalir` editorial; `śalibos` es variante contextual, no equiparación léxica demostrada. Formas existentes no acreditan glosa exacta.
5. **Serreta I (IBR-PLM-0009):** `śalir` editorial junto a `śalirg` y lecturas alternativas SALIRG/SALIRIG; la diferencia de trazo sigue pendiente de cotejo independiente y no produce glosa validada.
6. **ROK, KA_KE, KU, UTUR_KUTUR:** Write los usa como **relatores/familias funcionales** en una reconstrucción parcial. La exactitud de las direcciones y los roles continúa abierta en los gates del Core; no deducir glosas finales de Write.
7. **Falsificaciones y pseudoescrituras:** los objetos `EXCLUDED_CONTROL` permanecen en la matriz pero fuera de cualquier promoción semántica; no sumarlos a evidencia positiva.

## Cobertura y bloqueo de «todas las inscripciones»

La ejecución cubre **todos los 38 objetos del registro público curado**, no las 3.406 ENTRY del FULL3406 ni los miles de renglones del Excel Folch: el original FULL3406 fue recuperado en una copia de respaldo según `docs/LEGACY_FULL3406_RECOVERY_2026-11-03.md` (3.406 UID; 1.799 grupos no excluidos; TRAIN 2378 / VAL 346 / HOLD 623 / EXCLUDED 59), pero su **JSON de 4.081.128 bytes no forma parte del árbol público de GitHub inspeccionado en esta ejecución**. Su disponibilidad documentada anteriormente no autoriza reconstruir su contenido a partir de resúmenes ni a consultar HOLD como si fuese TRAIN.

El Excel Folch de Drive está localizado como fuente original, pero **no se extrajeron y cotejaron aquí todas sus celdas, marcas editoriales o imágenes**. El `crosswalk_initial_v1.csv` es un índice anterior de concordancias, no un análisis textual masivo.

No existe, en las fuentes de Write consultadas, una base de transcripciones antiguas que cubra todas las inscripciones. Write contiene reglas semánticas parciales más un fallback fonográfico moderno. Comparar esta base con un corpus no significa evaluar traducciones ibéricas.

## Entregable de datos

[Matriz de 38 objetos frente a Write y Folch](../data/review/iberos_core_write_all_curated_crosswalk_20261207.csv) con:
- `object_id`, referencia, tipo de inclusión y dependencia;
- familias e intersección con Write (etiquetada FAMILY_LEVEL_ONLY);
- formas editoriales explícitas y variantes contextuales por objeto;
- estado de concordancia Folch y número de subentradas;
- prevención explícita de promoción semántica.

## Próxima ejecución verificable

1. Acceder por ruta autorizada a FULL3406 completo, verificar SHA `3cf66a5e9abbec2a8a356be3432d507da0d967d3310ffdeb3dc22878055d13a4` y realizar comparación **sin abrir el contenido HOLD a modelos en entrenamiento**.
2. Incorporar el Excel Folch con preservación de estilo editorial (negrita/subrayado) y conciliación `OBJECT_ID/PHYS_ID/LEAK_GROUP`.
3. Construir índice de lecturas `(objeto, cara, línea, inicio, fin, transcripción, fuente, variante)` para cotejo literal por ocurrencias. Comparar solo luego con los ocho conceptos/reglas de Write y los 40 conceptos CLDF.
4. Someter disputas textuales (Serreta SALIRG/SALIRIG, Andelo ekien frente a forma comparadora, etc.) al protocolo visual D2/D3 antes de uso semántico.
5. Probar cobertura/falsos positivos en HOLD bajo protocolo registrado y evaluación independiente; mantener intacto Core.

**Dictamen:** comparación estructural **realizada** para 38/38, traducción general / desciframiento **no demostrado**. El próximo cuello de botella no es el número de familias sino la disponibilidad de transcripciones completas, cotejo paleográfico e independencia de evaluación.
