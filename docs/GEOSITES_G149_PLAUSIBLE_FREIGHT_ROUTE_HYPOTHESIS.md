# GeoSites G-149 — Ruta hipotética de carga por el borde de la laguna (430–350 a. C.)

**Objetivo**: ofrecer una línea de investigación geográfica concreta para traslado de mercancías de La Picola a Ilici. **No es una carretera identificada ni transitable acreditada**. Coste adicional 0 EUR.

## Nueva fuente documental
El trabajo *La cetaria de Picola y la evolución del Portus Ilicitanus* (2005), pp.98–99, propone **conexión terrestre por el borde de la laguna de inundación** (figs.4–5). PDF abierto: https://www.santapola.com/turismo/cetaria_picola/pdf/Cetaria_congreso_sal.pdf . Es una hipótesis regional explícita, no coordenadas de la vía. No transferir la actividad de cetaria romana al siglo V a.C.

Moratalla (2015), *Saguntum* 47, estudia el Camino del Molar desde sur del territorio hasta Ilici; su antigüedad para 430–350 a.C. es conjetural. DOI: https://doi.org/10.7203/SAGVNTVM.47.5225 .

## Geometría generada de cero (EPSG:25830)
Referencias cartográficas auditadas (no puertas):
- A = La Picola BIC A1 (713265,4230490)
- B = La Alcudia Termas Orientales (701823.285,4234872.059)
- Distancia recta A–B = **12.252,154m**.

**Propuesta norte**: A → (713335,4230560) → (711800,4231650) → (709100,4233450) → (706100,4235100) → (703600,4235350) → B. Longitud recta acumulada de seis tramos = **13.002,787m**, exceso **6,13 %** respecto a recta; mínimo geométrico de este boceto, NO distancia real de camino.

**Control meridional**: A → (713335,4230560) → (711500,4229950) → (708500,4230300) → (705500,4231800) → (703000,4233300) → B. Longitud **13.286,331m**, exceso **8,44 %**, también sintético.

**Aviso obligatorio**: Todos los vértices intermedios son **inventados deliberadamente como parámetros de escenario matemático**, no localizaciones excavadas ni georreferenciadas de una costa antigua. Que el escenario norte tenga menor longitud poligonal no demuestra que esa franja fuera firme o transitable. La primera salida al NE es igualmente hipotética, no el azimut arqueológico de R2. Sin MDT ni paleoráster fechado no se conoce el mínimo físico y no se pueden comparar costes de pendiente, lodazales, vados o capacidad real de vehículos.

## Tiempo bajo velocidades elegidas, NO históricas
Para el tramo norte de 13,003km: 2km/h → **6,50h**; 3km/h → **4,33h**; 4km/h → **3,25h**, sin descansos, carga-descarga, pasos o dificultades. Estos son escenarios de cálculo, no tiempos reconstruidos.

## Predicciones diferenciadoras fijadas
P149-1. Si era viable una ruta terrestre junto al borde lagunar, deben encontrarse paleosuelos **fechados** de 430–350 a.C. en segmentos independientes del corredor norte.
P149-2. La salida NE de La Picola requiere identificar el cruce del foso o un mecanismo alternativo de acceso contemporáneo al tránsito.
P149-3. Buscar al menos dos segmentos de huellas de uso/compactación de terreno y su cronología y continuidad hacia Ilici, no meros caminos modernos.
P149-4. Valorar un itinerario por margen meridional si el norte queda excluido mediante dataciones y facies, no por una penalización ficticia.

## Reproducción
Entregados localmente: código Python, 12 pruebas unitarias, mapa matemático PNG, CSV de comparación logística y GeoJSON WGS84 con rutas **NO HISTÓRICAS** (las polilíneas sirven para interrogar datos futuros, no para incorporar a cartografía patrimonial como vías antiguas). No altera el Core, no despliega web ni se fusiona con main.
