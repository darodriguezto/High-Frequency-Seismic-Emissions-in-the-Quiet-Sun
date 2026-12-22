# Hilo A (MiHI, Hα): deriva, velocidad de fase y flujo de energía

Notas de trabajo del 2026-12-22. Corresponden a `notebooks/MiHI_fibril_wave_characterization.ipynb`, con cadencia de 1.33 s, hilo A, ventana de fotogramas 260–450 (09:13:35–09:17:49 UT) y deriva de grado 2. Las cifras actualizadas están en la **sección 12** del notebook, que se genera a partir de los resultados.

## 1. Cómo se calcula el flujo de energía

Fórmula de Van Doorsselaere et al. (2014, ApJ 795, 18), para ondas kink en tubos finos:

$$E=\tfrac12\,f\,(\rho_i+\rho_e)\,v^2\,c_{ph}$$

- **½(ρ_i+ρ_e)v²** es la energía de la oscilación por unidad de volumen. Entran las dos densidades porque una onda kink también mueve el plasma que rodea al tubo.
- **c_ph** es la velocidad a la que esa energía viaja a lo largo del hilo; con ella se pasa de energía por volumen a flujo (W/m²). Se supone una onda que se propaga: una onda estacionaria no transporta flujo neto.
- **f** es la fracción de superficie ocupada por tubos como este. Con f = 1 se obtiene el flujo dentro del hilo; con f = 1–10 %, el flujo medio en área, que se compara con las pérdidas radiativas.

| Ingrediente | Origen | Valor para A6 |
|---|---|---|
| v | **Medido**: v = 2πA/P del ajuste de A6 (onda sin deriva) | 3.38 ± 0.29 km/s |
| c_ph | **Medido**: retardos entre los 8 slits | 51 km/s (95 %: 33–88) |
| ρ_i | **Supuesto** (Leenaarts et al. 2012) | 10⁻¹⁰–10⁻⁹ kg/m³ |
| ρ_e/ρ_i | **Supuesto** | 0.1–1 |
| f | **Supuesto** (Petrova et al. 2025 usan 5 %) | 1–10 % |

Con valores típicos (ρ_i ≈ 3×10⁻¹⁰ kg/m³, ρ_e/ρ_i ≈ 0.3, f ≈ 3 %):
- dentro del hilo: ½ · 4.2×10⁻¹⁰ · (3380)² · 5.1×10⁴ ≈ **120 W/m²**;
- medio en área: × 0.03 ≈ **4 W/m²**.

**Comparación con Chae et al. (2024).** Estiman el flujo solo para su grupo II (V = 25 km/s, P = 5.3–6.3 min); para el grupo I (V = 7–11 km/s, P ≈ 2 min) dan velocidades pero no energía. La fórmula no aparece escrita en el artículo; sus 2.8×10⁶ erg cm⁻² s⁻¹ (= 2800 W/m²) se reproducen con F = ½ρV²v_A, con ρ = 10⁻¹³ g cm⁻³ y B = 10 G (v_A ≈ 89 km/s), sin factor de llenado. Es el caso f = 1, ρ_e → 0 de la fórmula anterior, con v_A en lugar de c_ph. Con esa fórmula y sus parámetros, A6 da ~51 W/m².

Equivalencia: 1 W/m² = 10³ erg cm⁻² s⁻¹.

## 2. Cómo se midió la velocidad de fase

Lo hace la sección 4 del notebook (`joint_fit`), y es una propiedad del hilo, no de un slit:

1. **Ajuste conjunto.** Los 8 slits (A1–A8, separados 200 km a lo largo del eje) se ajustan con el mismo periodo P y el mismo amortiguamiento. Cada slit conserva su amplitud, su fase φ_j y su deriva.
2. **De fase a retardo.** retardo_j = −(φ_j − φ̄)·P/2π: el instante en que la oscilación llega a cada slit.
3. **Recta retardo–posición.** La pendiente es la lentitud (s/km), y c_ph = 1/pendiente. El retardo cambia −27.6 s en 1400 km, lo que da c_ph ≈ −51 km/s. El signo negativo indica que los slits más lejanos del footpoint oscilan antes: la onda viaja **hacia el footpoint**.
4. **Comprobación independiente.** Los retardos por correlación cruzada de las series, sin usar el ajuste, dan −23 s/Mm (~43 km/s).
5. **Incertidumbre, por bootstrap (400 repeticiones).** Se remuestrean los residuos en bloques de 20 fotogramas (para respetar su correlación temporal) y los slits, y se repite el ajuste. El 95 % de las pendientes queda entre −30 y −11 s/Mm, es decir, c_ph = 33–88 km/s. Como el intervalo no incluye 0, la onda propaga.

Advertencia: el retardo no crece de forma uniforme; buena parte está en un escalón de −17 s entre A3 y A4. Por eso el intervalo es ancho.

## 3. Para qué sirve el Monte Carlo

La fórmula multiplica cinco cantidades con incertidumbres muy distintas, y la propagación lineal de errores falla:

1. **Rangos enormes.** ρ_i y f abarcan un factor 10 cada uno; la propagación lineal solo vale para errores pequeños.
2. **c_ph asimétrica.** Sale de 1/pendiente, y una pendiente cercana a 0 da velocidades enormes. Su distribución real es la de las pendientes del bootstrap, no una gaussiana.
3. **ρ y f no tienen error**, solo un rango plausible de la literatura.

Por eso se sortean 100 000 combinaciones: ρ_i, ρ_e/ρ_i y f de forma **log-uniforme** en su rango (igual probabilidad por década); v de una gaussiana con su error; c_ph de las pendientes del bootstrap. Con cada una se calcula E y se da la mediana (4.0 W/m² para A6), el intervalo del 68 % (percentiles 16–84: 1.4–11) y el del 95 % (2.5–97.5: 0.6–27).

**Ese intervalo no es un error de medida.** Indica qué energía es compatible con lo medido si ρ y f están en los rangos supuestos. En A6, ρ y f explican ~90 % de la varianza de log E; v y c_ph, el resto. Restringir ρ y f es lo que más mejoraría la estimación.

## 4. Hipótesis sobre el origen de la deriva

Lo que está demostrado (sección 12.3): la deriva es común a todo el hilo (correlación media 0.96 entre slits) y no es instrumental (sin restar el movimiento de la imagen la deriva neta es casi la misma, 241–336 km, y la tendencia de ese movimiento es solo de 9–20 km). Lo que no está demostrado es su origen físico.

Las dos hipótesis no se excluyen: los movimientos de los footpoints (granulación, modos p de 5 min) desplazan la estructura y a la vez excitan ondas kink de periodo largo. Lo que las separa es si el movimiento **se invierte** y si **sigue al footpoint**.

### a) Arrastre de la estructura por el movimiento del footpoint

Predice que el footpoint se mueve en la misma dirección que la deriva (proyectada en perpendicular a la fibrilla) a ~1 km/s, que es típico de elementos magnéticos empujados por la granulación; que la deriva es casi simultánea en todo el hilo (~28 s de retardo en 1.4 Mm a ~50 km/s, poco frente a 4 min, como se observa); y que no se invierte.

Pruebas, de más a menos útil:
1. **Seguir el footpoint en el propio MiHI** (continuo, parámetro 31, o alas de Hα, 0.066″/px). La ROI está centrada en el footpoint y los slits están a 2.1–3.0 Mm. Comparar su velocidad proyectada sobre `tdir` con la deriva (correlación y retardo). Muy factible: mismo cubo y coalineado.
2. **Controles.** Medir la deriva de los hilos B y C y de estructuras lejos del footpoint. Si todas se desplazan igual, apunta a un efecto de gran escala; si solo las ancladas a ese footpoint, apoya a). Barato.
3. **HMI.** Centroide de la concentración positiva en `MAG_24` (45 s, ~348 km/px); 250 km en 4 min es menos de 1 px. Marginal. El LCT fotosférico promedia en decenas de minutos y ~2–3 Mm: solo contexto.

### b) Superposición con una onda de periodo largo

Si la ventana W es mucho más corta que el periodo largo P_L, un trozo de sinusoide se desarrolla en Taylor como constante + recta + parábola, que es lo que absorbe el polinomio. Como la deriva de A6 es casi monótona durante ~250 s, haría falta P_L ≳ 6–8 min, amplitud ~150 km y v ~2 km/s. Chae et al. (2024) encuentran oscilaciones de 5.3–6.3 min en esta región (grupo II, aunque con 24–27 km/s y en otras fibrillas), y los modos p de ~5 min son un excitador natural.

Si la fibrilla vive menos que un periodo largo, ninguna medida dentro de su vida distingue una onda larga de una deriva. El amortiguamiento no ayuda: una fracción de ciclo amortiguada sigue pareciendo un polinomio.

Pruebas:
1. **Alargar la base de tiempo.** La serie MiHI dura 1037 s y el tiempo-distancia de A6 muestra el hilo antes y después de la ventana. Seguirlo con criterios más relajados y ver si la posición vuelve hacia atrás (onda) o sigue avanzando (deriva); comparar polinomio y sinusoide larga con AIC/BIC. Factible; es la prueba más directa.
2. **Coherencia espacial.** Si B, C o el ensamble de fibrillas muestran el mismo desplazamiento lento en fase, apunta a una oscilación de gran escala.
3. **Doppler.** Con polarización elíptica, la tendencia lenta de v_LOS debería seguir a la velocidad de la deriva y cambiar de signo con ella; un arrastre daría un Doppler casi constante. Factible pero poco concluyente (la LOS mezcla estructuras).
4. **Compatibilidad con un seno.** Con deriva de grado 3, x‴ = −ω²x′ da un P_L implícito. Barato pero débil con 250 s.

### Otras explicaciones a tener presentes
- **Movimiento aparente en Hα** (cambio de opacidad o de carga de masa): comparar la deriva en el núcleo y en las alas de Hα.
- **Salto del seguimiento** (pendiente en A7 y A8 hacia t ≈ 490–500 s; en A6 no se ve).

### Consecuencia para la energía
- Si es a), la deriva no es flujo de onda (contribuye al trenzado del campo, calentamiento «DC»): quitarla es correcto.
- Si es b), la deriva sí lleva flujo de onda: con v_L ≈ 1.5–2 km/s frente a 3.4 km/s, sería un 20–35 % más.
- Contar la deriva como si fuera la onda de 131 s multiplicaría la energía por ~4.

### Orden recomendado
1. Seguir el footpoint en el continuo de MiHI y medir la deriva de B y C (discrimina a).
2. Alargar el seguimiento de A6 a toda la serie y buscar una inversión (discrimina b).
