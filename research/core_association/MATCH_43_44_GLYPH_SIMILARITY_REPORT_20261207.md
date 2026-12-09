# MATCH-43/44 — Comparación signo a signo contra signario gráfico de 286 códigos

Fecha: 2026-12-07. Procesamiento de las imágenes de la Moleta del Remei (figs. 4 y 5, edición original) y de las siluetas tipográficas de la fuente pública iber.ttf v5.0 de Cathalaunia, descargada en la ejecución y **no redistribuida**. Signario catalogado en IberOS: `data/review/cathalaunia_signary_candidates_286_v1.csv` (286 códigos, no todos unívocos ni verificados). SHA-256 de la fuente: `e813586103914b8fc610f0de404a2a380f1f75190611acf065f2c1cf1f8f3233`.

## MATCH-43: fragmentos sueltos
[GitHub Actions #47873886255](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47873886255) — éxito. **248 formas de referencia tipográfica comparables** (excluye las clases especiales y códigos de revisión), **188 componentes de imagen**, ranking de cinco variantes para cada uno. Métrica de solapamiento de trazos normalizados con tolerancia de un píxel y penalización de distinta densidad. Umbrales exploratorios: similitud ≥90% y ventaja ≥8 puntos sobre la segunda mejor alternativa. **CERO coincidencias cumplen ambos criterios**. CERO signos completos acreditados. El ranking no utiliza las etiquetas fonéticas para ordenar.

Los 248 autorretrievals tipográficos dieron 100%, porque cada plantilla se compara consigo misma. **Esto es un control trivial de funcionamiento, NO una validación de reconocimiento real**. Los porcentajes de semejanza **no** son probabilidades de lectura.

## MATCH-44: probar uniones de componentes
[GitHub Actions #47874196491](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47874196491) — éxito. **384 configuraciones**: 188 componentes individuales más **196 pares de componentes cercanos**, conservando los cinco candidatos por configuración. El detector utiliza las máscaras auténticas de componentes conexos (en MATCH-43 se comparaban recortes de grises binarizados dentro de cajas, por lo que la representación **no es idéntica**).

**Una sola configuración satisface los umbrales de forma y separación**: dibujo de figura 5, ID de componente conexo original `132`, **un solo componente**, primera variante **`r2`**, semejanza **90,21%**, margen frente al segundo **8,49 puntos**. Se marca exclusivamente `REVIEW_PRIORITY_NOT_VERIFIED`.

**Precaución crucial:** esta coincidencia NO surgió de unir fragmentos. Además, dado que MATCH-43 y MATCH-44 utilizan máscaras ligeramente diferentes, **no es legítimo presentar 0→1 como una mejora validada por el ensamblaje**. Sigue pendiente inspeccionar si el componente `132` es un signo entero, tinta perteneciente a otra figura, borde o daño. Es un resultado algorítmico registrado, no una lectura de `r` demostrada.

Existen otras siluetas con semejanza >90% pero márgenes insuficientes, como `ba?` con 95,74% y diferencia 2,94 puntos, que DEBEN abstenerse.

## Estado de validación
- 286 códigos catalogados, 248 formas procesables, 188 componentes iniciales, 196 parejas de fragmentos.
- **1 prioridad de revisión, 0 signos reconocidos con independencia, 0 transliteraciones nuevas válidas, 0 traducciones**.
- Ninguna cifra constituye acierto prospectivo o validación interyacimientos.
- No se puede activar automáticamente el Core con esta información.
- Todo candidato exige recorte gráfico íntegro con coordenadas, confirmación visual sobre la foto y el dibujo cuando sea posible, y un control negativo contra daños/no-escritura.

## Siguiente experimento falsable
Auditar el componente `F5/132` con su imagen contextual y una revisión visual sin mostrar el supuesto `r2`. Determinar si es un signo completo antes de revelar el ranking. Comparar frente a la edición solo después de congelar la decisión. Si falla, registrar el falso positivo; si supera, mantener etiqueta como hipótesis hasta confirmar por un segundo indicio o documento independiente. **No ajustar umbrales a esta misma pieza**.

Artefactos JSON y métricas (sin fuente ni fotografía): [MATCH-43](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47873886255/artifacts/16083623886), [MATCH-44](https://github.com/estebanmolinaruiz-art/IberOS/actions/runs/47874196491/artifacts/16085425709).

Protección: Core / FULL3406 / C594 / C474 / C539 / C541 intactos. Coste adicional 0 €.
