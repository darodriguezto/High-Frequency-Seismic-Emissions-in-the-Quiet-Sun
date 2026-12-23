# AIA 304 con WoW + *motion magnification* sin promedio temporal

Notas de estudio, 2026-12-23. El análisis está en `notebooks/comparacion_Ha_304.ipynb`, **sección 9**. Los resultados están en `results/2018_08_25/comparacion_Ha_304/`. Continúa a `docs/notas_MM_k10_y_criterios_significancia.md`, que explica la cadena con media móvil, k = 10 y los criterios de significancia.

**Resultado principal: sin promedio temporal tampoco hay ninguna oscilación significativa en 304, ni con k = 5 ni con k = 10.** Lo que sí cambia es la lectura de la continuidad de las crestas: con la media móvil estaba inflada.

---

## 1. Qué se hizo

### La cadena

| | Antes (secciones 3–7) | Ahora (sección 9) |
|---|---|---|
| 1 | Media móvil de 3 fotogramas (36 s) | — |
| 2 | WoW bilateral de cada imagen promediada | WoW bilateral de **cada fotograma original** |
| 3 | MM, k = 5 y k = 10, `WIDTH` = 12 fotogramas (144 s) | MM, k = 5 y k = 10, `WIDTH` = 12 fotogramas (144 s) |

- **Entrada:** el cubo `wow` del archivo `cubes_aia304_25min_k5_w12.npz` (WoW bilateral fotograma a fotograma, sin promedio). Se comprobó recalculándolo: diferencia relativa de 3×10⁻⁶.
- **Ventana:** 25 min alrededor de 09:12 UT, 126 fotogramas a 12 s.
- **Lo único que sigue promediando en el tiempo es MM,** por construcción: suaviza la fase de cada escala con una ventana de `WIDTH` fotogramas para separar el movimiento del ruido. Sin ese suavizado no hay magnificación.

### Lo que no cambia

- **Los datos originales y sus medidas.** Periodos, amplitudes, significancias y límites superiores se miden en la intensidad original, que nunca pasó por la media móvil. Los límites superiores (370–570 km) son los mismos.
- **Los slits:** `S_B1`–`S_B3` sobre la línea de campo L0 (2, 3.5 y 3.7 Mm), `S_B4` en el lado que baja (3.0 Mm) y `S_Ha` como control en la vertical del slit A6.
- **Los seguidores:** el de la sección 4 para el original; el de datos magnificados (paso de 1.4″ por fotograma, huecos de hasta 4 fotogramas) para MM.
- **Los 60 sitios al azar, las semillas y los criterios de detección** (sección 8). Así, cualquier diferencia se debe solo a quitar la media móvil.

### Comprobación de que lo anterior se reproduce

Para añadir la sección 9 se volvió a ejecutar el notebook completo. **Todos los CSV y figuras de las secciones 1–8 salieron idénticos byte a byte**, así que el análisis anterior se reproduce exactamente.

## 2. Resultados

### 2.1 Ruido de la imagen (sección 9.1)

Diferencia rms entre fotogramas consecutivos, dividida por la desviación típica del cubo (0 = imagen fija; cuanto mayor, más cambia de un fotograma al siguiente):

| Cubo | Sin media | Con media de 3 fotogramas |
|---|---|---|
| Original | 0.44 | — |
| WoW | **0.78** | 0.38 |
| WoW + MM, k = 5 | 0.66 | 0.51 |
| WoW + MM, k = 10 | 0.81 | 0.68 |

El WoW realza las estructuras finas, y con ellas el ruido de cada fotograma. La media móvil lo ocultaba.

### 2.2 Ganancia efectiva (sección 9.2)

El mismo hilo sintético de la sección 7.2 (perfil gaussiano, σ = 2 px, contraste 30 %, fondo y ruido de 304), pasado por WoW → MM sin media, con las mismas semillas. Ganancia = amplitud de la sinusoide ajustada al periodo inyectado / amplitud inyectada.

| P [s] | 48 | 72 | 96 | 120 | **132** | 144 | 192 | 240 | 360 |
|---|---|---|---|---|---|---|---|---|---|
| k = 5, sin media | 3.35 | 4.70 | 4.25 | 5.29 | **4.50** | 4.68 | 4.88 | 3.61 | 2.04 |
| k = 5, con media | 1.19 | 3.26 | 3.59 | 4.61 | **3.97** | 4.25 | 4.83 | 3.39 | 2.11 |
| k = 10, sin media | 6.47 | 9.11 | 8.27 | 9.88 | **8.49** | 8.98 | 9.26 | 6.82 | 3.56 |
| k = 10, con media | 2.17 | 6.53 | 6.92 | 8.86 | **7.70** | 8.20 | 9.19 | 6.68 | 3.31 |

- **Al periodo de Hα (130 s, interpolado): 4.6 (k = 5) y 8.7 (k = 10)**, frente a 4.1 y 7.9 con media. Un ~10 % más.
- **La diferencia grande está en los periodos cortos:** a 48 s la ganancia se multiplica por ~3. La media de 3 fotogramas dejaba ~1/3 de la amplitud a ese periodo.
- **El WoW solo no amplifica** (0.8–1.2 en todos los periodos).
- **No es lineal:** con k = 10, a 132 s, baja de 11.9 (0.1 px ≈ 43 km) a 7.8 (0.8 px ≈ 350 km). Las amplitudes «MM / ganancia» tienen al menos un 20–30 % de incertidumbre y son solo orientativas.

### 2.3 Continuidad y seguimiento (sección 9.3)

Correlación entre fotogramas consecutivos del perfil del slit (1 = estructuras continuas, 0 = sin memoria):

| Versión | Correlación (5 slits) | Cresta más larga [fotogramas] |
|---|---|---|
| Original | 0.59–0.79 | — |
| WoW sin media | 0.56–0.66 | — |
| WoW con media | 0.89–0.92 | — |
| k = 5 sin media | 0.58–0.70 | 71–77 |
| k = 5 con media | 0.72–0.82 | 75–77 |
| k = 10 sin media | **0.42–0.53** | 61–68 |
| k = 10 con media | 0.57–0.68 | 65–74 |

- **La media móvil inflaba la continuidad.** Con una media de 3 fotogramas, dos fotogramas consecutivos comparten 2 de sus 3 imágenes, así que se parecen aunque solo haya ruido. La comparación justa con el original es sin media.
- **Sin media, MM no mejora la continuidad respecto al original con ningún k,** y con k = 10 la empeora claramente. Las crestas se rompen en franjas casi verticales.
- **Aun así se siguen crestas oscuras en todos los slits** (61–77 fotogramas; mínimo para analizarlas: 40).
- `S_B2` gana una cresta brillante seguible con k = 5 (59 fotogramas). Salta de −3″ a +4″: es un salto entre estructuras, no una oscilación.

Medida de la cresta oscura (la que se sigue en todos los slits):

| Slit | Mejor P, k = 5 / k = 10 [s] | FAP, k = 5 / k = 10 | p al periodo de Hα, k = 5 / k = 10 | A / ganancia, k = 5 / k = 10 [km] |
|---|---|---|---|---|
| `S_Ha` | 166 / 100 | **0.023** / 0.21 | 0.74 / 0.70 | 27 / 19 |
| `S_B1` | 97 / 99 | 0.37 / 0.49 | 0.66 / 0.17 | 37 / 58 |
| `S_B2` | 194 / 193 | 0.69 / 0.38 | 0.24 / 0.47 | 70 / 36 |
| `S_B3` | 81 / 193 | 0.92 / 0.67 | 0.18 / 0.12 | 76 / 60 |
| `S_B4` | 95 / 100 | 0.63 / 0.59 | 0.41 / 0.97 | 45 / 7 |

Los mejores periodos con MM caen a menudo en 81–100 s, donde ahora la cadena amplifica más que con la media. Las amplitudes divididas por la ganancia (7–76 km) son del orden de la de Hα (71 km), pero **no son medidas**: los sitios al azar dan lo mismo (2.4).

### 2.4 Control con 60 sitios al azar (sección 9.4)

Los mismos sitios y semillas que en la sección 7.4:

| Versión | Crestas seguibles | FAP < 0.05 | Mejor P a ±20 % de P_Hα | Mediana de A aparente al periodo de Hα | Percentil 95 |
|---|---|---|---|---|---|
| Original | 77/120 | 0 % | 13 % | 109 km | 251 km |
| k = 5, con media | 84/120 | 0 % | 27 % | 242 km | 513 km |
| **k = 5, sin media** | 84/120 | 0 % | 21 % | 260 km | **502 km** |
| k = 10, con media | 82/120 | 0 % | 22 % | 346 km | 610 km |
| **k = 10, sin media** | 90/120 | 0 % | 21 % | 309 km | **689 km** |

- **Ningún sitio al azar es significativo en ninguna versión:** quitar la media no hace que MM engañe a la prueba de ruido rojo.
- **MM sigue acercando el periodo dominante al de Hα** (21 % frente al 13 % del original), aunque algo menos que con media y k = 5.
- **Una onda como la de Hα tampoco destacaría.** Con la ganancia sin media aparecería como ~330 km (k = 5) o ~610 km (k = 10). En los dos casos queda por debajo del percentil 95 de un sitio cualquiera (502 y 689 km).

### 2.5 Veredicto (sección 9.5)

Los mismos criterios de la sección 7.5:
- **Oscilación:** FAP o p al periodo de Hα < α = 0.0033 (Bonferroni) **en los datos originales**.
- **Candidato visual:** FAP o p < 0.05 en los datos magnificados **y** amplitud por encima del 95 % de los sitios al azar (`rank` < 0.05).

**Ningún slit es una oscilación ni un candidato visual, ni con k = 5 ni con k = 10 sin media.** FAP de 0.02 a 0.92, p al periodo de Hα de 0.12 a 0.97 y `rank` de 0.10 a 0.94.

El caso que más se acerca es `S_Ha` con k = 5: FAP = 0.023, pero a 166 s, con p = 0.74 al periodo de Hα y `rank` = 0.80. No se repite con k = 10 (FAP 0.21) ni en el original (0.88). Con tantas pruebas (sección 8), es lo esperable por azar.

## 3. Conclusiones

1. **El resultado no cambia:** 304 no muestra la oscilación de Hα en los slits guiados por el campo, con o sin media móvil, con k = 5 o k = 10. Los límites superiores de los datos originales siguen siendo 370–570 km (5–8 veces la amplitud de Hα).
2. **Quitar la media hace la cadena sensible a periodos cortos** (desde ~50 s), pero la imagen es mucho más ruidosa.
3. **La continuidad de las crestas con media era en parte artificial.** Sin media se ve que, en 304, MM no mejora la continuidad respecto al original con ningún k.
4. **Para las figuras de 304:** con media móvil y k = 5 los diagramas son más limpios; sin media, k = 5 es aceptable para ilustrar; **k = 10 sin media no es recomendable**, porque el ruido domina.
5. **Lo que limita no es el realce, sino la resolución y la señal/ruido de AIA.** Ninguna combinación de WoW, media y k hace que una señal al periodo de Hα se distinga de un sitio cualquiera.

## 4. Limitaciones

- **MM sigue promediando en el tiempo** (`WIDTH` = 144 s): no existe una versión de MM «sin promedio».
- **La ganancia se calibra con un hilo sintético** (gaussiano, contraste 30 %) con el ruido de 304. Un hilo real de 304, más ancho y menos contrastado, puede tener otra ganancia.
- **Solo 3 realizaciones de ruido por periodo** en la calibración: la dispersión de la ganancia (`sd`, 0.2–2.3) es grande.
- **La correlación entre fotogramas mide continuidad, no señal:** baja tanto si MM amplifica ruido como si la estructura cambia de verdad.
- Todo lo anterior vale para las estructuras que AIA resuelve (≳ 1″). Un hilo de ~250 km como el de Hα no se resuelve.

## 5. Archivos

En `results/2018_08_25/comparacion_Ha_304/`:

- `mm_gain_noavg_304.csv`: ganancias sin media (y, para comparar, las de la sección 7.2 con media).
- `continuity_noavg.csv`: correlación entre fotogramas y longitud de las crestas, con y sin media.
- `tracking_304_noavg.csv`: seguimiento en el original y con k = 5 y k = 10 sin media.
- `offtarget_control_noavg.csv`: control con 60 sitios al azar, las cinco versiones de los datos.
- `comparison_304_noavg.csv`: veredicto por slit.
- `fig7_time_distance_304_noavg.png`: diagramas tiempo-distancia (original, k = 5 y k = 10 sin media).
- `fig8_series_periodograms_noavg.png`: series sin deriva y periodogramas.
- `cube_aia304_25min_mm_wow_k{5,10}_w12.npz`: no se versionan (`.gitignore`); la sección 9.1 los regenera en segundos.
