# AIA 304 con WoW + *motion magnification* k = 10, y qué significa "no pasa la prueba"

Notas de estudio, 2026-12-23. El análisis está en `notebooks/comparacion_Ha_304.ipynb`, secciones 7 (k = 10) y 8 (criterios de significancia). Los resultados están en `results/2018_08_25/comparacion_Ha_304/`.

**Resultado principal: con k = 10 tampoco hay ninguna oscilación significativa en 304.**

---

## 1. Qué se hizo

- **Cadena:** la misma de antes. Media móvil de 3 fotogramas → WoW bilateral por fotograma → MM (DTCWT, basada en la fase, `WIDTH` = 12 fotogramas = 144 s), ventana de 25 min alrededor de 09:12 UT. Solo cambia k (de 5 a 10), aplicado al mismo cubo WoW guardado.
- **Slits:** los mismos. `S_B1`–`S_B3` son perpendiculares a la línea de campo potencial L0, la asociada al hilo A de MiHI, a 2, 3.5 y 3.7 Mm de altura (lado que sube desde el footpoint, dentro del rango de 304, 2–6 Mm). `S_B4` está en la misma línea a 3.0 Mm, en el lado que baja, fuera de la ROI. `S_Ha` es el control en la vertical del slit A6 de Hα.
- **Regla de medida:** periodos, amplitudes y significancias se miden en los datos **originales**. MM sirve para ver y para comparar.
- Las secciones 3–6 del notebook siguen con k = 5, para poder comparar.
- **Comprobación previa:** con k = 5, `magnify_motions_2d` reproduce exactamente (diferencia 0) el cubo que ya se usaba. Así, cualquier diferencia se debe solo a k.

## 2. Resultados con k = 10

### Ganancia efectiva (sección 7.2)

Se mide con un hilo sintético con el fondo y el ruido de 304, que pasa por la cadena completa. Ganancia = amplitud de la sinusoide ajustada al periodo inyectado / amplitud inyectada (3 realizaciones de ruido).

- Al periodo de Hα (130 s): **≈ 7.9 ± 1.5 con k = 10** y **≈ 4.1 ± 0.7 con k = 5**. Pasar de k = 5 a 10 multiplica la ganancia por ≈ 1.9, no por 2.
- Es máxima entre ~100 y 200 s (la ventana que fija `WIDTH`), justo donde está el periodo de Hα, y cae fuera: con k = 10, 2.2 a 48 s y 3.3 a 360 s.
- No es lineal: con k = 10 baja de 10.5 (amplitud de 0.1 px ≈ 43 km) a 7.4 (0.8 px ≈ 350 km). Las amplitudes "MM / ganancia" tienen al menos un 20–30 % de incertidumbre y son solo orientativas.
- **Corrección a la sección 5:** allí se usaba una ganancia de 5.6 para k = 5, que estaba sobreestimada por dos motivos. Se calculó con el fondo de 171, que tiene más señal que 304, y con el rms del centroide, que en datos ruidosos incluye el ruido amplificado. Con el mismo ruido y P = 132 s, el rms daba 5.8 y el ajuste de la sinusoide 4.3. Esa columna era solo una referencia; queda anotado en la ficha del principio del notebook.

### Seguimiento de crestas (sección 7.3)

- Con los parámetros de la sección 4 (paso máximo 0.7″ por fotograma, huecos de hasta 2 fotogramas), ninguna cresta de `S_B1`–`S_B4` en k = 10 llega a los 40 fotogramas mínimos.
- Para los datos magnificados se usó un paso de 1.4″ y huecos de hasta 4 fotogramas, **igual para k = 5, k = 10 y los sitios al azar**, porque MM también multiplica la velocidad aparente. El original se sigue como antes. Con este seguidor, se siguen crestas en todos los slits (la oscura, 65–74 fotogramas).

### k = 10 amplifica sobre todo el ruido

- La correlación entre fotogramas consecutivos del perfil del slit (1 = estructuras continuas, 0 = sin memoria) es de 0.57–0.68 con k = 10. Queda por debajo incluso de la del original (0.59–0.79); con k = 5 era de 0.72–0.82. En los diagramas, las crestas de k = 10 se rompen en franjas casi verticales.
- Las ondulaciones se ven más, pero no son más significativas. En `S_Ha` la cresta oscila de forma llamativa (±2″), pero su pico (165 s) tiene FAP = 0.28 y la p al periodo de Hα es 0.75.
- En los cinco slits: **FAP 0.11–0.92, p al periodo de Hα 0.30–0.92, `rank` frente a sitios al azar 0.42–0.89.** Ninguno es oscilación, ni siquiera candidato visual.

### Control con 60 sitios al azar (sección 7.4)

- Ningún sitio al azar es significativo en ninguna versión de los datos (FAP < 0.05 en el 0 %): MM no engaña a la prueba de ruido rojo.
- MM sí acerca el periodo dominante al de Hα: el mejor periodo cae a ±20 % de P_Hα en el 13 % de las crestas originales, el 27 % con k = 5 y el 22 % con k = 10. Ver un "periodo de ~2 min" en datos magnificados no prueba nada por sí solo.
- La amplitud aparente al periodo de Hα crece con k aunque solo haya ruido: mediana 109 km (original), 242 km (k = 5), 346 km (k = 10); percentil 95 con k = 10, **610 km**.
- Una onda como la de Hα (71 km) × 7.9 daría **~560 km aparentes**, por debajo de ese percentil: ni con k = 10 destacaría sobre un sitio cualquiera.

### Recomendación

Para las figuras de 304, **k = 5** da diagramas más limpios. k = 10 puede rendir mejor en datos con más señal, como 171 o MiHI. Los límites superiores (370–570 km) no dependen de k, porque se miden sin MM.

## 3. Qué significa que una oscilación "no pasa la prueba" (sección 8)

Que una serie de 304 no pase quiere decir que no cumple el **criterio de detección, fijado antes de ver los resultados**. Que su forma o su periodo parezcan de onda no basta.

1. **Que la cresta se pueda seguir** al menos 40 fotogramas (8 min, unos 3.7 periodos de Hα). Si no, no hay serie que analizar (`not trackable`). Es un requisito, no un criterio estadístico.
2. **FAP global frente a ruido rojo** (`red-noise FAP`): la probabilidad de que el ruido dé un pico así en *algún* periodo entre 48 y 500 s.
   - Se quita una deriva polinómica de grado 2 y se calcula el periodograma.
   - Modelo nulo: ruido rojo AR(1), en el que cada valor recuerda parte del anterior, con la misma autocorrelación a un fotograma que la serie. Se simulan 2000 series con los mismos huecos y el mismo detrend. Se usa ruido rojo porque las series solares tienen más potencia a periodos largos; con ruido blanco, cualquier pico largo parecería significativo.
   - En cada periodo, la *p local* es la fracción de simulaciones con tanta potencia como la serie. La FAP es la fracción de simulaciones que alcanzan una p local tan pequeña **en cualquier periodo**.
   - **Por eso un pico que cruza la línea discontinua del 95 % del periodograma no basta.** Esa línea vale periodo a periodo, y con unos 60 periodos lo normal es que el ruido la cruce en alguno. Ejemplo: `S_Ha` con k = 10 la cruza a 165 s y su FAP es 0.28.
3. **Prueba al periodo de Hα** (`p at P_Ha`): ¿hay más potencia justo a 130 s de la que daría el ruido rojo? El periodo se fija de antemano, así que no se paga la búsqueda en 60 periodos. Es la prueba más sensible para "la misma onda que en Hα".
4. **Corrección por número de pruebas (Bonferroni).** En la sección 4 hay 15 pruebas: 5 slits × 3 medidas (cresta brillante, cresta oscura, patrón). Sin corregir, la probabilidad de al menos un falso positivo sería 1 − 0.95¹⁵ ≈ 54 %. Para mantener el riesgo total en 5 %: **α = 0.05/15 = 0.0033**. Para la intensidad (5 slits), 0.05/5 = 0.01.
5. **Control con sitios al azar** (`rank vs off-target`): la fracción de slits al azar con una amplitud igual o mayor al periodo de Hα. No supone ningún modelo de ruido. Una señal real debería tener `rank` < 0.05.

**Sensibilidad (no es criterio de detección).** Se inyecta en el diagrama original una sinusoide de P = 130 s y amplitud conocida, y se repite todo el análisis. El límite superior es la amplitud que se recupera el 95 % de las veces.

### Los casos que más se acercaron

| Slit y medida | Valor | Umbral | Por qué no pasa |
|---|---|---|---|
| `S_B4`, patrón completo | FAP = 0.021 | 0.0033 | Menor que 0.05 sola, pero hay 15 pruebas. Su pico está a ~300 s, no a 130 s, y al periodo de Hα da p = 0.56. |
| `S_B3`, intensidad dI/I ≈ 5 % | p = 0.035 | 0.01 | No pasa la corrección. El 12 % de los sitios al azar alcanza esa variación. Mejor periodo, 152 s. |
| `S_B2`, intensidad dI/I ≈ 4 % | p = 0.047 | 0.01 | El 17 % de los sitios al azar la alcanza. `S_B2` y `S_B3` se solapan: no son dos indicios independientes. |
| `S_B2`, cresta oscura | FAP = 0.076 | 0.0033 | Ni siquiera < 0.05. Periodo de 371 s. |
| `S_B1`, cresta oscura | FAP = 0.102 | 0.0033 | Ni siquiera < 0.05. Periodo de 236 s. |
| `S_B1`, cresta oscura, k = 5 (seguidor MM) | p = 0.026 | — | Son datos magnificados, y no se repite en el original (0.28) ni con k = 10 (0.34). |

**Como referencia, la onda de Hα sí pasa:** en el slit A6, FAP global = 0.011 y p al periodo = 0.001, que pasaría incluso el umbral de 0.0033.

**En una frase:** "no pasa la prueba" quiere decir que ninguna serie de 304 tiene una FAP global ni una p al periodo de Hα por debajo del umbral corregido, y que sus amplitudes están dentro de lo que da un sitio cualquiera. **No** descarta la onda en 304: si existe, su amplitud está por debajo del límite superior (370–570 km, 5–8 veces la de Hα), algo que el método no puede resolver con AIA.

## 4. Archivos

En `results/2018_08_25/comparacion_Ha_304/`:

- `mm_gain_k5_k10_304.csv`: ganancias de k = 5 y k = 10 por periodo.
- `continuity_k5_k10.csv`: correlación entre fotogramas y longitud de las crestas.
- `tracking_304_k5_k10.csv`: seguimiento en original, k = 5 y k = 10.
- `offtarget_control_k5_k10.csv`: control con 60 sitios al azar.
- `comparison_304_k10.csv`: veredicto por slit.
- `fig5_time_distance_304_k10.png`: diagramas tiempo-distancia (original, k = 5, k = 10).
- `fig6_series_periodograms_k10.png`: series y periodogramas.
- `cube_aia304_25min_mm_wowavg_k10_w12.npz` (12 MB): no se versiona (`.gitignore`); la sección 7.1 lo regenera en segundos.
