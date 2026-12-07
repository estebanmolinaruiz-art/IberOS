# IberOS — cruce CLDF / Core curado (2026-12-07)

**Estado:** matriz documental automatizada, NO validación semántica. Fuente externa Martín Valladolid (2026), repositorio [martinva/martinvalladolidiberian](https://github.com/martinva/martinvalladolidiberian), CLDF `forms.csv` y `parameters.csv`; fuente IberOS `data/curated/iberos_curated_objects_v1.jsonl`. No se ejecutan nuevas lecturas de fotografías ni se atribuye una traducción al Core.

## Resultado reproducible

- Formas externas procesadas: **64**; unidades léxicas distintas: **64** (número derivado de identificadores, cotejar con catálogo del autor: 40).
- Formas con coincidencia por etiqueta de familia IberOS: **12**; estas coincidencias son **familia documental, NO aparición comprobada de la forma en cada objeto**.
- Formas con referencia epigráfica explícita coincidente en las fichas públicas curadas: **2**; requieren confirmación de alias, edición, signos y segmentación.
- Formas sin esas coincidencias: **52**. La ausencia no indica inexistencia en FULL3406 ni en todo el corpus.
- Significados confirmados gracias a este cruce: **0**.

## Metodología y precauciones

Se copiaron los valores `Form`, `Inscriptions`, el grado `Certainty` y los códigos `Provenance_Author/Jury` declarados por la fuente. Las coincidencias de familia solo se generan para un diccionario explícito de equivalencias gráficas (`kutu/kutur/kudur → KUTUR`, `baites/baides → BAIDES`, `iunstir → IUNSTIR`, `ekiar/egiar → EGIAR_EKIAR`, `erder/erter → ERDER`, `ban → BAN`, `śalir → SALIR`). Las correspondencias de referencias se buscan de manera textual; por ejemplo, `A.04.06a` frente a `A.04.06` pueden requerir conciliación de cara/objeto. En ningún caso debe interpretarse este enlace como una lectura de imagen.

Los grados A/B/C y los glosarios son **valoraciones del autor externo**, NO un gold de traducción ni grados científicos autorizados por IberOS. La evaluación futura debe contrastar hipótesis rivales sobre objetos físicamente independientes y citas primarias.

## Hipótesis competidoras especialmente relevantes

| Forma externa | Propuesta externa | Control IberOS exigido |
| --- | --- | --- |
| `kutu/kutur/kudur` | «escrito/documento» | KUTUR gate prospectivo abierto; comparación de soporte, fórmulas, alógrafos y negativos |
| `baites/baides` | «testigo/depositario» | BAIDES/BATIR: no fijar rol exacto sin control ajeno a la secuencia |
| `śalir` | «plata/valor monetario» | SALIR: separar contexto de metal, función contable y equivalencia léxica |
| `sorse` | «ocho» | el caso C.1.8 no sirve como ancla física según IberOS; no promover N8 |
| `abaŕ` | «diez» | buscar nuevos conteos medidos no usados en formulación |
| `ekiar/egiar` | «hacer» | comparar contexto de producción con otras funciones sin asumir traducción |

## Siguiente prueba prioritaria

Revisar manualmente las filas `EPIGRAPHIC_REFERENCE_MATCH_REVIEW` contra la edición primaria y fotos; después desarrollar un contraste de presencia / ausencia y posición que compare un modelo léxico con uno morfológico y un baseline nulo usando agrupación por objeto físico. Para SCI-SEM-05 persiste la necesidad de una tercera lámina con papeles/direcciones acreditadas desde evidencia externa.

**Archivo machine-readable:** [`data/review/iberos_cldf_lexical_crosswalk_20261207.csv`](../data/review/iberos_cldf_lexical_crosswalk_20261207.csv).
