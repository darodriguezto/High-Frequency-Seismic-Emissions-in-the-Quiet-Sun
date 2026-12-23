# Onda transversal de la fibrilla de Hα (MiHI, hilo A): procedimiento y resultados

Notas de estudio, 2026-12-23. El análisis está en `notebooks/MiHI_fibril_wave_characterization.ipynb`; la **sección 12** resume los resultados del hilo A y la **sección 10** da las conclusiones. Los resultados están en `results/2018_08_25/MiHI_fibril_waves/`.

Las cifras de estas notas se copiaron de las salidas del notebook (cadencia de 1.33 s, hilo A, fotogramas 260–450, deriva de grado 2). **No se actualizan solas**: si cambia la configuración, manda el notebook.

Notas relacionadas:
- `docs/notas_deriva_y_energia_hilo_A.md`: detalle de la deriva, la velocidad de fase, el Monte Carlo de la energía y las hipótesis sobre el origen de la deriva.
- `docs/notas_MM_k10_y_criterios_significancia.md`: búsqueda de la misma onda en AIA 304.

**Resultado principal:** el hilo A oscila transversalmente con **P = 130 ± 2 s** y **A ≈ 71 km (v ≈ 3.4 km/s)** en el slit de referencia A6. La onda **se propaga hacia el footpoint a ~51 km/s** y transporta **~4 W/m² promediado en área**, muy por debajo de las pérdidas radiativas de la cromosfera.

---

## 1. Datos y cadencia

- **Cubo:** `data/2018_08_25/cubes/all_atm_2comp.fits` (MiHI, SST). 778 fotogramas de 116 × 126 px, 0.066″/px (≈ 48 km/px). Faltan 2 fotogramas (después de los índices 127 y 415), que se conservan como huecos en el eje temporal.
- **Parámetros usados:** 32 = intensidad del núcleo de Hα (donde se sigue el hilo), 0 = v_LOS de Hα (Doppler), 31 = continuo fotosférico (referencia del movimiento de la imagen).
- **Marco:** la imagen está volteada horizontalmente (`np.fliplr`), y los slits se definen en ese marco.
- **Tiempos:** la cabecera no tiene `DATE-OBS`. Se usan el inicio (**09:07:48 UT**) y la cadencia (**1.33 s**) publicados por Chae et al. (2024). Es coherente con el cubo: 778 + 2 perdidos = 780 pasos, y 780 × 1.33 s = 1037 s, la duración publicada.
- **Por qué importa la cadencia:** el análisis se hace en número de fotograma y se convierte al final. Por eso P, τ ∝ Δt; v, c_ph, B ∝ 1/Δt; E ∝ 1/Δt³. Las longitudes (A, anchura, λ) no cambian.

| Cadencia [s] | P [s] | v [km/s] | \|c_ph\| [km/s] | E [W/m²] | B sísmico [G] |
|---|---|---|---|---|---|
| 0.8 (eje del cubo, solo numera fotogramas) | 78 | 5.4 | 84 | 16.0 | 14.1 |
| 1.24 | 122 | 3.5 | 54 | 4.3 | 9.1 |
| 1.3 (elección anterior) | 127 | 3.3 | 52 | 3.7 | 8.7 |
| **1.33 (adoptada)** | **130** | **3.2** | **51** | **3.5** | **8.5** |

(Valores del hilo completo, sección 8 del notebook.)

## 2. Procedimiento

### 2.1 Control del movimiento de la imagen (sección 0.2)

El seeing residual o el guiado moverían todas las estructuras a la vez y podrían imitar una oscilación transversal. Se mide el desplazamiento del continuo fotosférico por correlación cada 4 fotogramas (correlación media entre pasos 0.994), se acumula y se **resta** de la posición de los hilos: `x = x_raw − SHIFT · tdir`. Todas las posiciones son, por tanto, relativas a la fotosfera.

Su recorrido es de 35–83 km, y su amplitud al periodo de la onda, de ~14 km.

### 2.2 Eje del hilo y slits (sección 1)

1. En el slit original H3 se sigue el mínimo de intensidad del hilo a partir de una semilla.
2. En varios fotogramas se recorre el hilo a pasos de 1 px: la dirección la da el **tensor de estructura** y la posición se corrige al mínimo de intensidad.
3. La **mediana temporal** de esos trazos, ajustada con una parábola, es el eje de equilibrio. Se usa la mediana porque un trazo instantáneo incluye la propia onda.
4. Se ponen slits perpendiculares al eje cada **200 km**, de ±700 km de largo y 3 px de ancho. La coordenada `u` crece alejándose del footpoint (se comprueba con las coordenadas helioproyectivas: los slits del hilo A están a 2.1–3.0 Mm del footpoint).

Se analizan tres hilos: **A** y **B**, elegidos de antemano, y **C**, que apareció al hacer el seguimiento.

### 2.3 Seguimiento (sección 2)

- La semilla se propaga de slit a slit en el fotograma de referencia, para que todos sigan **el mismo** hilo.
- En cada fotograma se ajusta una **gaussiana invertida con fondo lineal** a ±250 km del mínimo.
- **Ajuste descartado** si: error del centro > 40 km, FWHM fuera de 90–600 km (90 km ≈ límite de difracción), profundidad < 3σ del ruido, centro pegado al borde de la ventana, o salto > 4σ respecto a la mediana móvil.
- **Slit aceptado** si tiene ≥ 80 % de fotogramas válidos y correlación ≥ 0.7 con el desplazamiento mediano de todos los slits. Se usa el tramo contiguo más largo (máximo 9 slits).

Resultado: **hilo A, 8 slits aceptados de 17** (A1–A8, u = −600 a +800 km, 1.4 Mm de eje), 94 de 1480 ajustes descartados y error mediano del centro **4 km**. El hilo B solo se sigue en 2 slits (en los demás se funde con un hilo vecino hacia el fotograma 330); el hilo C, en 9.

**Ventana del hilo A:** fotogramas 260–450, **09:13:35–09:17:49 UT** (~4.2 min, ~1.9 ciclos). Se fijó a mano, sin un criterio documentado.

### 2.4 Modelo de la onda (sección 3)

$$x(t)=\underbrace{\textstyle\sum_k c_k t^k}_{\text{deriva}} + A_0\, e^{-\gamma (t-t_0)}\sin\!\left(\frac{2\pi (t-t_0)}{P}+\varphi\right)$$

- **Deriva y onda se ajustan a la vez.** La deriva es un polinomio de grado 2 (`POLY_DEG`). Una media móvil exigiría una ventana mayor que el periodo, y con 2–3 ciclos recortaría la serie o deformaría la onda. Los coeficientes lineales salen de mínimos cuadrados y P y γ, de una búsqueda no lineal.
- **Amortiguamiento.** Se ajusta γ = 1/τ, que puede ser 0 o negativo, en vez de τ, que diverge sin amortiguamiento. Si el intervalo de γ incluye 0, solo se da un límite inferior de τ/P.
- **Amplitud.** `A` es la amplitud media en la ventana (raíz cuadrática media de la envolvente), y **v = 2πA/P**.
- **Incertidumbres.** Bootstrap por bloques de residuos (bloques de 20 fotogramas, 400 réplicas), porque los residuos están correlacionados en el tiempo. Se suma en cuadratura la diferencia al usar deriva de grado 1 o 3 (error sistemático de la deriva).
- **Comprobación de sesgo.** Con una sinusoide sintética de 80 km y P = 128 s, el mismo muestreo (~1.9 ciclos), ruido de 15 km y una deriva aleatoria, el ajuste recupera **80 ± 2 km** con grados 1, 2 y 3: el polinomio no absorbe la onda.

### 2.5 Significancia (sección 3)

- Periodograma de Lomb-Scargle de la serie sin deriva, en 40–250 s.
- **FAP frente a ruido blanco:** muy optimista (sale 0 en todos los slits), porque el desplazamiento es una serie suave. Se da, pero no cuenta.
- **Prueba frente a ruido rojo AR(1), la que cuenta:** 2000 series simuladas con la misma autocorrelación a un fotograma, el mismo muestreo y el mismo detrend.
  - `p local red`: probabilidad al periodo medido.
  - `FAP red`: global, corregida por haber buscado en todos los periodos.
  - La autocorrelación se estima con la onda incluida, así que la prueba es conservadora.

### 2.6 Otras medidas

- **Wavelet** (sección 3.1): Morlet de la serie mediana con el nivel del 95 % de Torrence & Compo (1998). Con 2–3 periodos casi todo cae cerca del cono de influencia: es una comprobación visual, no una prueba independiente.
- **Doppler y polarización** (sección 3.2): v_LOS en la posición del hilo, con la misma deriva quitada y una sinusoide ajustada **al periodo del desplazamiento**. El desfase entre v_LOS y la velocidad transversal indica la polarización (0°/180° lineal, ±90° elíptica).
- **Anchura** (sección 3.3): búsqueda de un modo *sausage* en el FWHM, deconvolucionado como w = √(FWHM² − 87²) km.

### 2.7 Velocidad de fase (sección 4)

1. **Ajuste conjunto:** los 8 slits con el mismo P y el mismo γ; cada slit conserva su amplitud, su fase φ_j y su deriva.
2. **Retardos:** retardo_j = −(φ_j − φ̄)·P/2π. Comprobación independiente: retardos por correlación cruzada de las series.
3. **Recta retardo–posición** con todos los slits: la pendiente es la lentitud (s/km) y c_ph = 1/pendiente. Se ajusta la lentitud porque cruza el cero sin divergir. Signo negativo = los slits lejanos oscilan antes = **la onda viaja hacia el footpoint**.
4. **Error:** bootstrap por bloques aplicado a la vez a todos los slits, más remuestreo de slits.
5. **Criterio:** si el intervalo del 95 % de la lentitud incluye 0, no hay propagación medible.

### 2.8 Energía y sismología (secciones 6 y 7)

$$E=\tfrac12\,f\,(\rho_i+\rho_e)\,v^2\,c_{ph} \qquad B=c_k\sqrt{\mu_0(\rho_i+\rho_e)/2}$$

(Van Doorsselaere et al. 2014, válida para f ≲ 0.1.) v y c_ph se miden; ρ_i (10⁻¹⁰–10⁻⁹ kg/m³), ρ_e/ρ_i (0.1–1) y f (1–10 %) se **suponen** y se sortean de forma log-uniforme en un Monte Carlo de 100 000 combinaciones. El razonamiento está en `docs/notas_deriva_y_energia_hilo_A.md`, secciones 1–3.

B sísmico se compara con |B| de la extrapolación potencial (HMI de 09:12 TAI) en el eje, a 1–3 Mm de altura.

## 3. Resultados del hilo A

### 3.1 Parámetros por slit

| Slit | u [km] | P [s] | A [km] | v [km/s] | τ/P (95 %) | p local red | FAP red | R² |
|---|---|---|---|---|---|---|---|---|
| A1 | −600 | 125 ± 17 | 58 ± 12 | 2.9 | > 1.7 | 0.000 | 0.013 | 0.90 |
| A2 | −400 | 128 ± 25 | 52 ± 11 | 2.5 | > 1.7 | 0.001 | 0.022 | 0.85 |
| A3 | −200 | 110 ± 38 | 37 ± 23 | 2.1 | > 1.2 | 0.009 | 0.111 | 0.73 |
| A4 | 0 | 120 ± 22 | 60 ± 19 | 3.1 | > 1.1 | 0.037 | 0.228 | 0.71 |
| A5 | 200 | 128 ± 17 | 69 ± 6 | 3.4 | creciente | 0.004 | 0.067 | 0.89 |
| **A6** | **400** | **131 ± 10** | **71 ± 5** | **3.38 ± 0.29** | creciente | **0.001** | **0.011** | **0.92** |
| A7 | 600 | 133 ± 5 | 88 ± 7 | 4.1 | > 1.7 | 0.003 | 0.030 | 0.88 |
| A8 | 800 | 130 ± 8 | 91 ± 9 | 4.4 | > 2.9 | 0.000 | 0.012 | 0.90 |

- **Periodo común** (ajuste conjunto de los 8 slits): **130.3 ± 2.1 s**. Entre 127 y 160 s según el grado de la deriva.
- **Significancia:** los 8 slits superan el 95 % frente a ruido rojo al periodo medido; **5 de 8** lo superan también con la FAP global. Los slits no son independientes entre sí.
- **La amplitud parece crecer al alejarse del footpoint** (de ~40–60 km a ~90 km), pero no es firme: en A7–A8 el ajuste gaussiano está sesgado (sección 3.7). Con el mínimo de intensidad, A5–A8 quedan en 58–71 km.
- **Sin amortiguamiento medible:** P/τ entre −0.26 y 0.16 (95 %).
- Las velocidades instantáneas alcanzan máximos de 6–14 km/s.

**Slit de referencia A6** (`best_slit.npz`, sección 9.1): sin huecos de seguimiento > 4 s, el mayor R² (0.92) y la FAP global más baja (empatada). Es el que usa `comparacion_Ha_304.ipynb`.

### 3.2 Deriva del hilo (secciones 3.0b y 12.3)

Además de la onda, toda la fibrilla se desplaza lentamente de lado:

- **238–340 km en ~4 min (1.0–1.5 km/s), siempre en el mismo sentido.** En A6: recorrido de 264 km y deriva neta de −238 km.
- **Común a todo el hilo:** la correlación media entre las derivas de los slits es **0.96** (mínimo 0.81).
- **No es instrumental:** sin restar el movimiento de la imagen, la deriva neta casi no cambia (241–336 km), y la tendencia de ese movimiento es solo de 9–20 km.
- **Es 1.5–4.8 veces la excursión pico a pico de la onda (2A).** Cómo se quite domina la amplitud medida.
- **Comprobación independiente del modelo** (sección 3.0c): el eje de equilibrio empírico de A6 (puntos medios entre máximos y mínimos consecutivos) difiere del polinomio en 15 km RMS con grado 2, frente a una amplitud de 71 km.
- **El aparente escalón de ~100 km hacia t ≈ 490–500 s** (sobre todo en A7 y A8) no es un escalón de la deriva ni un salto a otro hilo: es el semiciclo descendente de la onda, exagerado en A7–A8 por el ajuste gaussiano. Ver la sección 3.7.

Su origen físico no está demostrado. Hay dos hipótesis: (a) arrastre de la estructura por el movimiento del footpoint, o (b) una onda de periodo largo (≳ 6–8 min) de la que la ventana solo ve una fracción. Las pruebas propuestas están en `docs/notas_deriva_y_energia_hilo_A.md`, sección 4.

### 3.3 Propagación

| Medida | Valor |
|---|---|
| Pendiente retardo–posición (fase) | −19.7 s/Mm (95 %: −30.1 a −11.3) |
| Pendiente por correlación cruzada | −23.3 s/Mm (95 %: −37.1 a −11.7) |
| **c_ph** | **51 km/s (95 %: 33–88), hacia el footpoint** |
| Caso estacionario 2L/P (solo como referencia) | 53 km/s |

- El intervalo de la lentitud no incluye 0, así que la onda **propaga**.
- **Robustez:** con deriva de grado 1 o 3, recortando la ventana 20 fotogramas por cada lado o quitando un slit cada vez, c_ph queda entre **36 y 63 km/s**, siempre con el mismo signo. Sin restar el movimiento de la imagen, 55 km/s.
- **El retardo no crece de forma uniforme:** buena parte está en un escalón de −17 s entre A3 y A4. Por eso el intervalo es ancho. Ese escalón es en parte un artefacto del seguimiento gaussiano: con el mínimo de intensidad baja a −11 s y c_ph sale 56 km/s (sección 3.7).
- Que viaje hacia el footpoint sugiere una fuente remota o una reflexión, no una excitación en este footpoint.
- **Tubo delgado:** λ = c_ph·P ≈ 6.6 Mm, y R/λ ≈ 0.02. La aproximación se cumple.

### 3.4 Doppler, polarización y anchura

- **Polarización elíptica en 5 de 8 slits** (A3–A7): v_LOS oscila al periodo del desplazamiento (p de ruido rojo 0.001–0.007), con 2–2.6 km/s y un desfase de 84°–134°. En A6, v_LOS = 2.6 ± 0.2 km/s, desfase de 104 ± 12° y v_tot = √(v_pos² + v_LOS²) = **4.3 km/s**.
  - Es provisional: Chae et al. (2024) advierten que en esta región se superponen varias estructuras en la línea de visión.
- **Anchura:** FWHM de 195–313 km (deconvolucionada, 174–301 km), creciente con u.
- **Sin señal sausage coherente:** solo 2 de 8 slits tienen un pico de anchura con FAP < 0.05, y con periodos distintos (87 y 50 s), que no coinciden con P ni con P/2.

### 3.5 Energía (secciones 6, 6.1 y 12.4)

| Caso | v [km/s] | E media en área [W/m²] | E dentro del hilo, f = 1 [W/m²] |
|---|---|---|---|
| **A6, caso base** | **3.38 ± 0.29** | **4.0** (68 %: 1.4–11; 95 %: 0.6–27) | **126** (68 %: 57–285) |
| A6, deriva de grado 1 / 3 | 3.23 / 3.69 | 3.6 / 4.7 | 115 / 151 |
| A6, v total (con Doppler) | 4.28 | 6.4 | 203 |
| Hilo A, media de los 8 slits | 3.2 ± 0.9 | 3.5 (95 %: 0.3–30) | 111 (95 %: 16–590) |

- Frente a las pérdidas radiativas del Sol en calma (4000 W/m² en la cromosfera y 300 W/m² en la corona), es **~0.1 %** y **~1 %**: esta onda, por sí sola, no basta.
- **En A6, el 91 % de la varianza de log E viene de ρ y f**, que son supuestos. Restringirlos es lo que más mejoraría la estimación.
- **Si la deriva se contara como onda:** con una sinusoide pura sin término de deriva, P sale 222 s y E ≈ 3.2 W/m² (×0.8). Con la mitad del recorrido total (lo que daría un trazo a mano), E ≈ 15 W/m² (×3.9). Ninguno de los dos es energía de la onda de 131 s.
- **Con la fórmula de Chae et al. (2024)** (F = ½ρV²v_A, ρ = 10⁻¹⁰ kg/m³, v_A = 89 km/s, sin f), A6 da **51 W/m²**.
- **Evolución:** con la onda sin deriva solo hay dos semiciclos completos en A6, de 64 y 87 km (E de 3.3 y 6.1 W/m²). Indican una tendencia, no una curva.

### 3.6 Sismología

- **B sísmico = 8.5 G** (68 %: 5.5–13; 95 %: 3.8–19), frente a **2.8–5.8 G** del campo potencial a 1–3 Mm. Coinciden en orden de magnitud; con densidades cerca del límite bajo coinciden del todo.
- El ángulo entre el hilo y el campo potencial proyectado es de ~21°.
- **Cautelas:** B hereda el rango de densidad supuesto; c_ph podría incluir un flujo a lo largo del hilo; Chae et al. (2024) señalan que estos hilos **no siguen el campo potencial**; HMI diluye los elementos magnéticos pequeños.

### 3.7 Revisión del aparente salto de t ≈ 490–500 s (sección 4.1)

En las notas de trabajo (sección 11.2) quedó pendiente un salto brusco de ~100 km hacia t ≈ 490–500 s, muy visible en A7 y A8. Podía ser un salto del seguimiento a un hilo vecino, un escalón de la deriva o un movimiento real.

**Cómo se revisó** (2026-12-23):
1. Se marcaron todos los mínimos locales de intensidad del tiempo-distancia de cada slit entre 430 y 570 s, para ver si hay dos estructuras entre las que el seguimiento pudiera saltar.
2. Se siguió el hilo de otra manera: el **mínimo de intensidad** más cercano al del fotograma anterior (perfil suavizado 1 fotograma y 24 km, posición subpíxel con una parábola, paso máximo de 60 km). No supone ninguna forma de perfil. A esa serie se le resta el mismo movimiento de la imagen y se ajusta con las mismas funciones que la serie gaussiana.

**Resultado:**
- **No hay salto a otro hilo.** En los 8 slits hay un solo mínimo oscuro marcado, que se desplaza de forma continua.
- **El descenso es real y es la onda.** Entre ~470 y ~515 s el hilo baja ~150–200 km en ~20–30 s (~6–8 km/s): es el semiciclo descendente de la onda sumado a la deriva. Ocurre antes en los slits lejanos (A7–A8, ~470–490 s) que en los cercanos al footpoint (A1–A3, ~495–515 s), como corresponde a una onda que viaja hacia el footpoint.
- **No es un escalón de la deriva.** Con el mínimo, el residuo del ajuste en 480–520 s es como en el resto de la serie: el polinomio de grado 2 basta.
- **En A7 y A8 el ajuste gaussiano lo exagera.** Desde ~490 s el perfil se ensancha (FWHM de hasta 570–590 km) y se vuelve asimétrico, porque el hilo se mezcla con una zona oscura vecina. El centro gaussiano queda 30–55 km por debajo del mínimo, y A7 además pierde 11 fotogramas (481.5–496.1 s) por los criterios de calidad.

| | Centro gaussiano | Mínimo de intensidad |
|---|---|---|
| A en A7 / A8 | 88 / 91 km | 71 / 68 km |
| A en A5 / A6 | 69 / 71 km | 58 / 60 km |
| A en A1–A4 | 37–60 km | 41–58 km |
| P conjunto | 130.3 s | 124.4 s |
| Retardo A3 → A4 | −17 s | −11 s |
| c_ph | 51 km/s | 56 km/s |
| Slits con FAP frente a ruido rojo < 0.05 | 5 de 8 | 5 de 8 |
| Deriva neta | −238 a −340 km | −230 a −323 km |

**Conclusiones.** La onda, su periodo, su propagación hacia el footpoint y la deriva no dependen de cómo se defina la posición. La amplitud sí, en un ~15 %: en A6 baja de 71 a 60 km con el mínimo. «La amplitud crece hacia fuera» deja de ser firme, y el escalón de retardos entre A3 y A4 es en parte un artefacto. El resto del notebook sigue usando el centro gaussiano: esta revisión es una comprobación, no sustituye esas cifras.

## 4. Comparación con lo publicado (sección 8)

| Fuente | P [s] | A [km] | v [km/s] | Anchura [km] | c_ph [km/s] |
|---|---|---|---|---|---|
| **Este trabajo, hilo A** | **130 ± 2** | **37–91** | **2.1–4.4** (máx. 6–14) | 195–313 | **−51** (−88 a −33) |
| Chae et al. 2024, grupo I (FIL 1–4) | 120–130 | ~145–200 (de V y P) | 7–10 | 160–210 | ~60 |
| Chae et al. 2024, grupo II (fibrillas en abanico) | 320–380 | — | 24–27 | 130–160 | ~40 |
| Petrova et al. 2025 (MiHI, región activa) | 15 | 42 | 17.6 | — | < 110 |

**Coinciden** el periodo, la anchura y la velocidad de fase. **La amplitud no:** la nuestra es 2–3 veces menor.

**Causa principal: el tratamiento de la deriva** (sección 8.1). Chae et al. trazan a mano d = D sin(2π(t − t₀)/P) **sin término de deriva**. Medidas del hilo A con distintos criterios:

| Definición de la amplitud | A media [km] | V [km/s] |
|---|---|---|
| Este notebook: sinusoide amortiguada + deriva de grado 2 | 66 | 3.3 (1.8–4.5) |
| Deriva de grado 1, sin amortiguamiento | 77 | 3.9 (3.4–4.6) |
| Semiamplitud pico a pico, quitando deriva de grado 2 | 87 | 4.3 (2.3–5.4) |
| Ídem, quitando solo una deriva lineal | 102 | 5.1 (4.3–5.9) |
| **Semiamplitud pico a pico sin quitar la deriva** | **151** | **7.5 (6.2–9.8)** |

Sin quitar la deriva se recupera el rango publicado. **La amplitud de la oscilación del hilo A es de ~65–85 km (v ≈ 3.3–4.2 km/s).** Como E ∝ v², la diferencia es un factor 4–9 en energía.

Es una inferencia, no una prueba: Chae et al. no dan las coordenadas de sus slits ni los intervalos, y no se puede asegurar que el hilo A sea uno de sus FIL. Además, ellos miden sobre un ajuste de bisector de 0.5 Å y aquí se usa el núcleo de Hα de la inversión.

**Elección del hilo para AIA 304** (sección 5): con cinco criterios fijados de antemano (≥ 5 slits coherentes, ≥ 1.5 ciclos, error de P < 10 %, R² mediano ≥ 0.8 y retardo medible), A cumple 5/5, C 4/5 y B 3/5. **Se elige el hilo A.**

## 5. Limitaciones

1. **Pocos ciclos.** Solo ~1.9 ciclos en la ventana. Basta para detectar la onda frente a ruido rojo, pero no para medir el amortiguamiento ni seguir la evolución de la energía.
2. **Ventana elegida a mano** (fotogramas 260–450), sin un criterio objetivo documentado.
3. **Cadencia e inicio tomados del artículo**, porque el cubo no tiene tiempos. Si fueran otros, P, v, c_ph y E cambiarían según la tabla de la sección 1.
4. **Modelo de la deriva.** P varía entre 127 y 160 s según el grado del polinomio. El aparente escalón de t ≈ 490–500 s resultó no serlo (sección 3.7), así que el polinomio de grado 2 basta. Su origen físico (arrastre u onda larga) decide si aporta flujo de energía.
5. **Definición de la posición.** El centro gaussiano y el mínimo de intensidad difieren 15–30 km RMS. La amplitud cambia ~15 % según cuál se use (A6: 71 o 60 km), y en A7–A8 el gaussiano está sesgado cuando el hilo se mezcla con una zona oscura vecina.
6. **Propagación con intervalo ancho** (33–88 km/s), en parte por un escalón de retardos entre A3 y A4 que el seguimiento gaussiano exagera. Una corriente a lo largo del hilo se sumaría a c_ph.
7. **Densidades y factor de llenado supuestos.** Dominan la incertidumbre de la energía y de B sísmico. También las pérdidas radiativas de referencia están tomadas de citas secundarias.
8. **Doppler provisional.** La polarización elíptica podría deberse a estructuras superpuestas en la línea de visión.
9. **Dirección de propagación por aclarar:** la nuestra va hacia el footpoint, y en el artículo el grupo I parece ir hacia fuera de la concentración positiva.
10. **Coalineación MiHI–AIA** con un error de ~1″, y giro de la ROI aplicado como −23.05° (`MiHI_AIA_comparison.ipynb` usa el signo contrario).

## 6. Pasos pendientes (sección 11.5)

1. ~~Revisar el salto de t ≈ 490–500 s.~~ Hecho (sección 3.7): no es un salto real, y no hace falta un modelo de deriva con escalón.
2. Decidir qué definición de la posición usar para la amplitud y la energía (centro gaussiano o mínimo de intensidad), o dar la diferencia como error sistemático.
3. Definir una ventana de análisis objetiva.
4. Discriminar el origen de la deriva: seguir el footpoint en el continuo de MiHI y alargar el seguimiento de A6 a toda la serie (`notas_deriva_y_energia_hilo_A.md`, sección 4).
5. Comparar la energía con el límite superior de AIA 304 (A ≳ 370 km, v ≳ 18 km/s; ver `comparacion_Ha_304.ipynb`).

## 7. Archivos

En `results/2018_08_25/MiHI_fibril_waves/`:

- `fibril_wave_parameters.csv`: parámetros de la onda por slit (hilos A, B y C).
- `fibril_time_series.npz`: series de desplazamiento de cada slit.
- `best_slit.npz`: slit de referencia (A6) y su ventana; lo lee `comparacion_Ha_304.ipynb`.
- `slit_coordinates_for_AIA.csv`: slits en coordenadas helioproyectivas, con la ventana temporal.
- `energy_flux.csv`, `seismology.csv`, `robustness.csv`, `cadence_sensitivity.csv`, `comparison_published.csv`.
- `jump_review_A.csv`: centro gaussiano frente a mínimo de intensidad, por slit (sección 4.1 del notebook).
- Figuras:
  - `fig1_axes_and_slits.png`: ejes y slits.
  - `fig2_time_distance_{A,B,C}.png`: diagramas tiempo-distancia.
  - `fig3_fits_{A,B,C}.png`: ajustes y periodogramas.
  - `fig3b_drift_A.png`: deriva del hilo A.
  - `fig3d_jump_review_A.png`: revisión del aparente salto de t ≈ 490–500 s.
  - `fig4_wavelet.png`: wavelet.
  - `fig5_doppler_width.png`: Doppler y anchura.
  - `fig6_propagation.png`: retardos y velocidad de fase.
  - `fig7_aia304_first_look.png`: primera mirada en AIA 304.
  - `fig8_energy_flux.png`: energía.
  - `fig9_seismology.png`: sismología.
