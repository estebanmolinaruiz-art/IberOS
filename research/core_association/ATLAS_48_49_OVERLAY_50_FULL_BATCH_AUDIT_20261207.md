# IberOS — Auditoría de cobertura integral y atlas de superposiciones ATLAS-48/49 + OVERLAY-50

Fecha: 2026-12-07. Rama experimental, sin intervención sobre el Core ni alteración de C594/C474/C539/C541/FULL3406. Coste adicional 0 €.

## Resultados efectivamente ejecutados

**ATLAS-48:** [Actions #47881875254](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47881875254) SUCCESS. Se renderizaron los **286 códigos** del signario Cathalaunia original `iber.ttf` y se compararon con todos los **188 componentes conexos** detectados en las figuras originales Moleta del Remei (foto y calco). Con dos orientaciones se calcularon **107.536 puntuaciones de geometría**. Se guardó un ranking de cinco variantes con procedencia, clase y coordenadas para cada componente. 286 códigos renderizados no implica 286 formas arqueológicas únicas ni 286 signos fonéticamente verificados. Distribución de categorías del primer candidato: 95 AMBIGUOUS, 55 SINGLE_LABEL_CANDIDATE, 34 OTHER_OR_SPECIAL, 4 NEEDS_MANUAL_REVIEW. [Datos completos ATLAS-48](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47881875254/artifacts/16086677922).

**ATLAS-49:** [Actions #47882284800](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47882284800) SUCCESS de proceso, pero limitación de fuente. Se intentaron recuperar las **26 referencias SVG de IberOS Write** desde Wikimedia Commons; **solo una** se descargó y renderizó. 25 intentos fallidos registrados con su error en `source_manifest.json`. La única referencia esquemática descargada se comparó con los 188 componentes en dos orientaciones: **376 comparaciones adicionales**. No constituye segundo patrón arqueológico independiente. [Registro ATLAS-49](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47882284800/artifacts/16089000418).

**OVERLAY-50:** [Actions #47882611274](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47882611274) SUCCESS. Se produjeron **188 imágenes de superposición**, una por cada componente, con la mejor referencia de los 286 códigos, ajustando escala con proporción conservada, grosor del trazo (+/-2 iteraciones morfológicas) y traslación residual (±4 px); además, hoja de contacto de los primeros 30 candidatos, informe y ledger con ajustes. Las imágenes se mantienen temporalmente en un artifact de 24 horas debido a derechos de edición; el código permanece para regeneración. [**Descargar las 188 superposiciones y hoja de contacto**](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47882611274/artifacts/16088296387).

Ejemplos de OVERLAY-50 (IoU optimizado dentro de la misma imagen, NO probabilidad de reconocimiento):
| Figura/componente | Referencia top | Puntuación geométrica ATLAS-48 | IoU ajustado |
|---|---|---:|---:|
| F5-C0067 | ba1 | 96,30% | 94,21% |
| F5-C0081 | ba1 | 94,85% | 72,67% |
| F5-C0124 | ba1 | 90,60% | 49,49% |
| F5-C0024 | ke7? | 85,85% | 71,61% |

**Advertencia de falsación:** F5-C0067, C0081 y los restantes C0123–C0126 son líneas aisladas ya marcadas como no diagnósticas en PREDICT-46. Un IoU alto después de optimizar escala/grosor/traslación **no recupera la identidad del signo ni corrige su fragmentación**. Ninguna lectura semántica y ningún signo completo han quedado confirmados de modo independiente. El signo `ke7?` se mantiene como candidato tipográfico ambiguo sin confirmación arqueológica.

## Fuentes adicionales existentes pero sin imagen física utilizable en esta tanda
- `ibers_febrer_24.xls`, aportado por el usuario: libro legado BIFF con tipografías especiales; no se ha logrado importar visualmente de forma fiel como colección de imágenes de signos. No se inventan conversiones. El CSV parcial de correspondencias Folch/Huertas incorporado al proyecto tiene 3 filas conservadas como metadatos de fuentes, NO 3 nuevos glifos gráficos.
- Orleyl V/VII-B: la fuente Fletcher 1981 aportada previamente y sus recortes gráficos (110 reportados en FEED-27) no están montados aquí; se verificaron sus registros históricos, no se reprodujeron los 110 recortes.
- Serreta I: los dos lados de fotografía y calcos editoriales localizados anteriormente carecen de bytes del PDF reutilizables aquí.
- WebP/JPG de la web y glb ilustrativos: no deben computarse como testigos de escritura original sin acreditación arqueológica individual.

## Qué NO se ha probado
Ninguno de los 188 componentes de la Moleta se ha acreditado como **signo completo** por comparación independiente de fotografía y dibujo, ni con las lecturas editoriales enmascaradas. No se ha estimado precisión ni recuperación científica real, y estas pruebas NO son evaluación ciega prospectiva ni desciframiento.

## Próxima puerta de calidad
Recuperar a una misma ejecución Fletcher 1981 y Serreta 1992, importar correctamente el XLS con su fuente legible y conseguir revisiones independientes signo a signo. Congelar candidatos antes de consultar la lectura editorial. Reutilizar OVERLAY-50 para mostrar comparaciones, manteniendo las distintas funciones de puntuación separadas, sin promover al Core.
