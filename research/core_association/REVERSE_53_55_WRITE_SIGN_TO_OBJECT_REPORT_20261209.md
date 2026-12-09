# IberOS — REVERSE-53/54/55: buscar cada signo Write en inscripciones

**9 de diciembre de 2026.** Rama experimental de investigación. **Se ha invertido la dirección del reconocedor:** partir de los 26 valores del signario de IberOS Write, reunir sus variantes tipográficas documentadas, explorar regiones de imágenes epigráficas y registrar las propuestas por signo, conservando contradicciones y abstenciones. **Ninguna similitud geométrica se considera una lectura epigráfica confirmada.**

## 1. REVERSE-53 — índice inverso en Moleta
- [GitHub Actions #48309737198](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/48309737198): **SUCCESS**. Código: `research/core_association/reverse53_write_to_inscriptions.py`.
- Valores disponibles en Write: **26**. Valores con variantes de referencia Cathalaunia mapeadas: **25**. **ŕ** queda sin equivalencia confirmada de base; no equiparar a `r` por conjetura.
- Fuente original `iber.ttf` con SHA-256 `e813586103914b8fc610f0de404a2a380f1f75190611acf065f2c1cf1f8f3233`; signario original 286 códigos y variantes, entre los cuales no todas las formas corresponden a valores Write y algunas son ambiguas.
- Zonas examinadas: **68 componentes conexos de foto figura 4** y **120 componentes conexos de calco editorial figura 5**, ambos de **la misma pieza física, Moleta del Remei**. 188 regiones candidatas; **4.700 búsquedas** de signo-valor a región; máximo cinco propuestas por valor, con filtros para rayas aisladas y estado ABSTAIN.
- [Artefactos JSON y CSV reproducibles](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/48309737198/artifacts/16288016971), 30 días.

## 2. REVERSE-54 — transporte efímero de descriptores a otras imágenes
- [GitHub Actions #48309784227](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/48309784227): **SUCCESS**. Se calcularon **230 máscaras vectoriales rasterizadas** de variantes tipográficas vinculadas a 25 valores Write. `ŕ` queda sin template.
- Las máscaras se transfirieron como **artefacto temporal de investigación, un día**, sin publicar ni copiar el fichero de fuente. No se comparten archivos de fuentes tipográficas.
- Advertencia: compartir etiqueta convencional en Write y Cathalaunia **no demuestra** identidad exacta entre sus SVG y las variantes de fuente empleadas.

## 3. REVERSE-55 — segundo objeto: plomo fotografiado y aportado por el usuario
- Ejecución local sobre los bytes originales enviados a la conversación, **sin publicar la fotografía en el repositorio**.
- SHA-256 de la fotografía de plomo utilizada `41e07aa6917ea81a05677452def0e2fe411a40303a2f99c58fdd8e29536bf11a`.
- Delimitación de cuatro bandas de escritura presunta, con regiones aproximadas y **NO validadas como signos individuales**. Se extrajeron **1.009 ventanas de escritura presunta** y **347 ventanas de superficies aparentemente libres de escritura** (controles heurísticos no certificados).
- **311.880 comparaciones gráficas** de las 1.356 ventanas con 230 variantes, mediante solapamiento bidireccional tolerante, normalización por caja y penalización de densidad.
- Se registraron cinco candidatas por valor, sin asumir que una ventana corresponde a un único signo.
- Se encontraron **25 mejores propuestas, pero solo 16 ventanas espaciales diferentes**. Las etiquetas `r, be, bo, ta, te, ko` comparten una misma ventana `(149,231,177,279)` en el plomo. Por tanto **la coincidencia no discrimina realmente entre muchos signos**.
- Dos valores `to, ku` comparten una ventana próxima al borde de la placa `(270,139,298,187)` con riesgo de medir el contorno físico y no una incisión.
- Los mejores porcentajes (`l` 88,88 %, `o` 82,46 %, `ba` 81,69 %) son **semejanza optimizada** frente a variantes tipográficas. No equivalen a sensibilidad, precisión, autenticación de la inscripción ni lectura científica.
- Los controles de fondo son solo regiones *supuestamente* sin escritura; pueden contener fracturas o grafías tenues, por lo que su percentil 95 no es una tasa empírica validada de falsos positivos.
- El archivo privado de conversación `IBEROS_REVERSE_WRITE_BUSQUEDA_PLOMO.zip` reúne 25 paneles de comparación fotográfica, la cola de revisión de 125 propuestas, el informe, el JSON, el código de ejecución local y un mapa de los ocho primeros candidatos. No se adjuntan las máscaras de signario ni los binarios de la fuente.

## Estado de validación y objetivo científico

**0 glifos completos corroborados por paleógrafo independiente. 0 equivalencias Write–foto certificadas. 0 lecturas fonéticas nuevas confirmadas. 0 traducciones.** Un porcentaje de solapamiento no debe transformarse en porcentaje de éxito de reconocimiento. Los resultados son válidos como índice de búsqueda y falsación, NO como entrenamiento positivo.

## Ruta reproducible hacia el aprendizaje

1. Obtener y catalogar más objetos físicos diferentes y sus fuentes primarias con localizador e imagen y permisos compatibles. Hesperia (https://hesperia.ucm.es/) y las publicaciones de la revista `Archivo Español de Arqueología` (por ejemplo, plomo de Xàbia/CIRNE) son candidatos a inventario documental, no entradas de entrenamiento automáticamente verificadas.
2. Delimitar signos enteros **sin lectura editorial visible** mediante revisión de la fotografía/calco, y guardar dos observaciones independientes donde sea viable.
3. Para cada valor Write verificar el emparejamiento gráfico preciso con SVG/otras fuentes, incluidos alógrafos duales y `ŕ`, sin extrapolar etiquetas de valores.
4. Adquirir positivos, negativos y abstenciones independientes; **solo** las etiquetas adjudicadas se usarán para aprendizaje posterior. Agrupar división train/holdout por objeto físico, no por recorte.
5. Contrastar el motor y una línea base de geometría sobre piezas completamente nuevas, registrando falsos positivos, falsos negativos y calibración antes de cualquier promoción al Core.

**Protegido:** Core y checkpoints C594/C474/C539/C541/FULL3406, sin cambios. **Coste adicional: 0 €.**
