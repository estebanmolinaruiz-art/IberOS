# OVERLAY-47 · Cotejo de superposición de seis candidatos Moleta

Fecha 2026-12-07. GitHub Actions [#47878898899](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47878898899): **SUCCESS**. Se localizaron las fuentes originales mediante SEGMENT-34 y la fuente de Cathalaunia del signo tipográfico `ba1` (código 83). Se verificó que cada índice de componente y caja coinciden exactamente con las predicciones congeladas PREDICT-46, evitando desplazar las zonas objetivo. Se generaron seis PNG con contexto arqueológico, silueta extraída y referencia superpuesta.

Las máscaras de origen se normalizaron a 128×128 conservando proporciones. Se probaron variaciones de grosor del trazo tipográfico (erosión hasta dos pasos, dilatación hasta tres) y desplazamientos de ±6 píxeles. La reflexión se aplicó solamente donde MATCH-45 la propuso previamente. La evaluación usa IoU binaria; porcentajes de área superpuesta, **no probabilidades de lectura**.

| Componente | IoU inicial | IoU ajustada |
|---|---:|---:|
| F5-C0067 | 61,27% | **81,86%** |
| F5-C0081 (reflejado) | 50,84% | **68,42%** |
| F5-C0123 | 32,02% | **43,17%** |
| F5-C0124 | 32,02% | **43,17%** |
| F5-C0125 | 31,78% | **43,07%** |
| F5-C0126 | 38,50% | **51,51%** |

**Dictamen:** ningún signo completo validado. Los seis candidatos son trazos lineales aislados con dos extremos y cero bifurcaciones; el ajuste optimizado puede crear parecidos visuales incluso cuando se trata de fragmentos, reglas del dibujo o daños. Esto NO confirma `ba1` ni ninguna lectura ibérica. Las puntuaciones de IoU no son directamente comparables con las puntuaciones de Chamfer de MATCH-45.

**Imagen y datos efímeros:** [artifact #16084799061](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47878898899/artifacts/16084799061), 6 PNG + JSON, duración 1 día para respetar derechos de las láminas editoriales. El código reproducible se conserva en `research/core_association/overlay47_fig5_signs.py`, sin archivos de la fuente ni de la publicación en el repositorio. Core y C594/C474/C539/C541/FULL3406 sin cambios. Coste adicional 0 €.

**Próxima prueba:** agrupar trazos completos dentro de tres líneas autentificadas, compararlos contra variantes no lineales y establecer revisión independiente para evitar falsos positivos de rectas simples.
