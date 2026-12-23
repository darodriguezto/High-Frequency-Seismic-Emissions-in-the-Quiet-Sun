# Estado del trabajo y perspectivas (2026-12-23)

Resumen guardado al cerrar la sesión para retomarlo después.

## Estado al cerrar

Todo lo de esta sesión está guardado en disco, pero **sin commit**:

- Revisión del aparente salto de t ≈ 490–500 s en el hilo A (Hα): sección 4.1 de
  `notebooks/MiHI_fibril_wave_characterization.ipynb`, sección 3.7 de
  `docs/caracterizacion_onda_fibrilla_Ha.md`, y en `results/2018_08_25/MiHI_fibril_waves/`
  los archivos `jump_review_A.csv` y `fig3d_jump_review_A.png`.
- AIA 304 sin promedio temporal: sección 9 de `notebooks/comparacion_Ha_304.ipynb`,
  `docs/notas_304_sin_promedio_temporal.md`, 5 CSV y 2 figuras `*_noavg*` en
  `results/2018_08_25/comparacion_Ha_304/`, y `.gitignore` (los cubos
  `cube_aia304_25min_mm_wow_k{5,10}_w12.npz` quedan ignorados).

Commits propuestos (pendientes de confirmar):

1. Revisión del aparente salto del hilo A en Hα.
2. AIA 304 sin promedio temporal.

Después de los commits hay que mostrar la lista y confirmar antes del push.

Siguiente paso propuesto y **todavía no empezado**: medir la potencia de egresión relativa
(percentil por banda) en la ROI de MiHI y en los dos footpoints de la línea L0, sobre todo
a 7–8 mHz; luego hacer una tabla de energía por capas y un resumen para Tom.

---

## Perspectivas para continuar (respuesta del 2026-12-23)

Primero lo que vi en los mapas, porque condiciona lo que se puede hacer con ellos:

- Los mapas de egresión (`data/2018_08_25/egress_pwr_*`) cubren de 2 a 11 mHz, en el plano z = 0, **integrados durante 24 h** y en unidades arbitrarias (enteros escalados, sin unidades en la cabecera).
- La ROI de MiHI ocupa ~278 px de esos mapas, unos 6 × 6 Mm. La holografía no resuelve detalles mucho menores que unos pocos Mm (confírmalo con la pupila que usaste), así que **la ROI entera son solo unos pocos elementos de resolución**.
- La onda de Hα dura ~4 min, y los mapas de egresión promedian un día entero.

Con esto en mente, mi lectura es la siguiente.

## 1. ¿Tiene sentido seguir en esta dirección?

Sí, pero con otra pregunta. "Seguir la misma onda desde la fotosfera hasta 304 y enlazarla con su fuente acústica" no se puede hacer con estos datos:

- AIA no resuelve la fibrilla.
- La holografía no resuelve la ROI y promedia 24 h.
- Ni siquiera la dirección de la onda en Hα apunta a que se excite en este footpoint: viaja **hacia** él.

Lo que sí se puede hacer, y es un resultado presentable, es un **balance de energía por capas para este loop, a la frecuencia de la onda**, con detecciones donde las hay y límites superiores donde no.

La pieza que lo une todo: **la onda de Hα tiene P ≈ 130 s, es decir, ~7.7 mHz**. Eso cae justo en tus bandas de egresión de 7–8 y 7–9 mHz, y por encima del corte acústico (~5.2 mHz), donde las ondas acústicas ya pueden propagarse hacia arriba. Eso te da una frecuencia común para comparar todas las capas, y encaja con tu tesis (holografía por bandas de frecuencia).

## 2. Cómo leer el resultado de 304 (no es un fracaso)

Que 304 no muestre la onda es un **límite superior con sentido físico**, no un resultado vacío. Se puede estimar qué amplitud se esperaría allí:

- Si el flujo de una onda kink se conserva (ρv²c_k constante, con B constante y c_k ∝ B/√ρ), la velocidad crece como v ∝ ρ^(−1/4).
- Si la densidad cae un factor 10–100 entre la altura de Hα y la de 304, v y A crecerían un factor ~1.8–3.2.
- Eso da **A ≈ 130–230 km en 304, por debajo del límite superior de AIA (370–570 km)**.

Es decir, **aunque toda la energía de la onda llegara a 304, AIA no la vería**. El argumento es mío y orientativo (B constante, densidades supuestas, sin pérdidas), pero es la conclusión honesta y útil: con AIA no se puede poner a prueba la transmisión de energía. Hace falta resolución tipo IRIS, o CHROMIS/CRISP del SST, si hubo coobservación ese día. Vale la pena preguntarle a Tom.

## 3. Cómo dar una energía "acústica" a partir de la egresión

La potencia de egresión no es una energía por sí misma: es potencia acústica relativa que sale de cada punto focal. Para pasarla a W/m² hay que calibrarla con el Doppler:

1. **Flujo acústico fotosférico con HMI**, en la misma banda y en la ROI: F_ac(ν) = ρ·P_v(ν)·v_g(ν), con v_g = c_s·√(1 − (ν_c/ν)²) por encima del corte. Es el método de Bello González et al. (2009, 2010); las cifras de quiet Sun hay que tomarlas de esos artículos. `DOPP_24` tiene 45 s de cadencia (Nyquist 11.1 mHz), así que alcanza.
2. **Egresión relativa**, P_egr(ROI)/⟨P_egr⟩(Sol en calma), por banda, e idealmente como percentil frente a la población de supergránulos que ya tienes. Esto dice si la zona del loop **emite más que un sitio cualquiera** a 7–8 mHz.
3. **Flujo local aproximado**: F_local ≈ (P_egr relativa) × F_ac de Sol en calma.

Hay que decir explícitamente sus limitaciones:
- HMI subestima la potencia a alta frecuencia: se forma alto y su cadencia la atenúa.
- La egresión está en z = 0 y promediada 24 h.
- El campo inclinado del footpoint baja el corte acústico.

Aun así, sirve para el orden de magnitud. Lo interesante es comparar el flujo acústico disponible a ~7.7 mHz (del orden de kW/m², según la literatura) con los **~4 W/m²** (promedio en área) o **~126 W/m²** (dentro del hilo) de la onda kink. La onda de Hα solo necesitaría una fracción mínima de la energía acústica.

## 4. Pruebas concretas que conectan las capas

1. **¿De dónde viene la onda?** En Hα viaja hacia el footpoint positivo, así que la fuente estaría al otro lado. Siguiendo la línea L0 (o la L1), mira la egresión en **el otro footpoint** frente al positivo y frente a la población de supergránulos, en las bandas de 7–9 mHz. Es barato (ya tienes líneas, ROI y mapas) y es la pregunta física más clara.
2. **Mapas de potencia de Fourier por banda en todas las capas**, en las mismas bandas que la egresión:
   - intensidad y Doppler de MiHI (17 min dan ~1 mHz de resolución);
   - AIA 304 y 171 (sin MM: potencia de la intensidad original);
   - Doppler de HMI.

   No pretende seguir una onda: dice si la zona del loop tiene más potencia a 7–8 mHz que su entorno **en cada capa**. Lo comparas con el percentil de egresión del mismo sitio.
3. **Egresión con una ventana corta** (1–3 h alrededor de 09:12), si tu código de holografía lo permite. Es más ruidosa, pero se acerca mucho más al tiempo de MiHI que 24 h.

## 5. Qué hacer estas horas, por prioridad

1. **Terminar 304 sin promedio temporal** (ya se está ejecutando) y cerrar esa parte. Recomiendo no invertir más en MM sobre 304: el rendimiento ya es muy bajo.
2. **(~2–3 h) Contexto acústico del loop:** egresión relativa y su percentil, por banda, en la ROI, en el footpoint positivo y en el otro footpoint de L0, con atención a 7–8 mHz.
3. **(~2 h) Tabla de energía por capas, a ~7.7 mHz:**
   - fotosfera: flujo acústico de HMI y egresión relativa;
   - Hα: flujo kink medido;
   - 304: límite superior, más la amplitud esperada por el escalado con ρ.

   Cada fila con sus supuestos.
4. **(~1 h) Resumen para Tom** (una página o pocas diapositivas). Con lo que hay hoy ya tienes:
   - **Robusto:** onda kink en Hα con P = 130 s, A ≈ 60–71 km (según cómo se defina la posición), propagación hacia el footpoint a 51–56 km/s, flujo de ~4 W/m², B sísmico ≈ 8 G y la deriva caracterizada.
   - **Restricción:** 304 no detecta la onda, y se explica por qué era esperable.
   - **Puente acústico:** la banda de 7–8 mHz y lo que salga de los puntos 2–3.

## 6. Preguntas para discutir con Tom

- ¿Le parece plausible la conversión de modos en el footpoint como fuente de la onda, sabiendo que viaja hacia el footpoint? ¿Reflexión, o fuente al otro extremo?
- ¿Hay coobservaciones del SST (CRISP o CHROMIS) o de IRIS para el 2018-08-25 que resuelvan la fibrilla más arriba?
- ¿Qué densidades y qué factor de llenado usar? Dominan el ~90 % de la incertidumbre de la energía.
- ¿Tiene sentido pedirte egresión en ventanas cortas?

No he cambiado nada a raíz de esta pregunta. La ejecución de 304 sin promedio sigue corriendo; cuando termine, cierro la sección 9 y su `.md` como acordamos.

¿Quieres que después haga el contexto acústico del loop (punto 2: egresión relativa por banda en la ROI y en los dos footpoints de L0)?

---

## Informe final de los análisis de 304 sin promedio y del salto en Hα

Terminé los dos encargos. No hay nada en commit todavía.

## 1. AIA 304 sin promedio temporal

La nueva **sección 9** de `notebooks/comparacion_Ha_304.ipynb` repite toda la cadena sin la media móvil de 3 fotogramas: WoW bilateral de cada fotograma y después MM con k = 5 y k = 10. Mantiene los mismos slits, seguidores, sitios al azar, semillas y criterios que antes. La nota está en **`docs/notas_304_sin_promedio_temporal.md`**.

**Resultado: tampoco hay oscilación**, ni con k = 5 ni con k = 10. Ningún slit llega a candidato visual:
- FAP: 0.02–0.92.
- p al periodo de Hα: 0.12–0.97.
- Posición frente a los sitios al azar (`rank`): 0.10–0.94.

Lo que más se acerca es `S_Ha` con k = 5: FAP = 0.023, pero a 166 s, y con p = 0.74 al periodo de Hα.

**Qué cambia al quitar la media:**
- **Ganancia de MM al periodo de Hα:** 4.6 (k = 5) y 8.7 (k = 10), frente a 4.1 y 7.9 con media. A 48 s es unas 3 veces mayor: la media se comía los periodos cortos.
- **La imagen es mucho más ruidosa:** la diferencia entre fotogramas consecutivos es 0.78 frente a 0.38.
- **La continuidad de las crestas con media era en parte artificial**, porque dos fotogramas promediados seguidos comparten 2 de sus 3 imágenes. Sin la media se ve que MM no mejora la continuidad respecto al original con ningún k, y que k = 10 la empeora (0.42–0.53 frente a 0.59–0.79).
- **Una onda como la de Hα seguiría sin destacar:** aparecería como ~330 km (k = 5) o ~610 km (k = 10), por debajo del percentil 95 de los sitios al azar (502 y 689 km).
- **Los límites superiores no cambian** (370–570 km), porque se miden en los datos originales.

Para comprobar que nada se rompió, ejecuté el notebook entero: todos los CSV y figuras de las secciones 1–8 salieron idénticos byte a byte.

## 2. Revisión del salto en Hα

Añadí la **sección 4.1** a `notebooks/MiHI_fibril_wave_characterization.ipynb`, con la figura `fig3d_jump_review_A.png` y la tabla `jump_review_A.csv`. También marqué el salto como revisado en las notas de la sección 11 y añadí la sección 3.7 a `docs/caracterizacion_onda_fibrilla_Ha.md`.

- No es un salto a otro hilo ni un escalón de la deriva. Es el semiciclo descendente de la onda, exagerado en A7–A8 por el ajuste gaussiano.
- Siguiendo el mínimo de intensidad: c_ph = 56 km/s (frente a 51), A6 = 60 km (frente a 71), y "la amplitud crece hacia fuera" deja de ser firme.

## Commits

Propongo dos commits, en español, uno por tema:
1. **Revisión del aparente salto del hilo A en Hα:** el notebook de Hα, su nota `.md`, la figura y el CSV.
2. **AIA 304 sin promedio temporal:** el notebook de 304, la nota nueva, los 5 CSV, las 2 figuras y `.gitignore` (excluye los cubos nuevos de 12 MB).

¿Hago esos dos commits?

Sigue pendiente lo que te propuse en el mensaje anterior: el contexto acústico del loop, es decir, la egresión relativa por banda en la ROI y en los dos footpoints de L0, con atención a 7–8 mHz. No lo he empezado.
