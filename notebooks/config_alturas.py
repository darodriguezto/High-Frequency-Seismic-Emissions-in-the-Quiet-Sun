"""Alturas de formación y colores de las líneas de campo, comunes a todos los notebooks.

Uso desde test/ o notebooks/:
    import sys; sys.path.insert(0, "../notebooks")
    from config_alturas import HA_RANGE, AIA304_RANGE, AIA171_MIN, LINE_COLORS
"""

HA_RANGE = (1.0, 3.0)       # Mm, Hα (orientativo)
AIA304_RANGE = (2.0, 6.0)   # Mm, He II 304 (orientativo)
AIA171_MIN = 10.0           # Mm, referencia para 171

# Color de cada línea: LINE_COLORS[i] es el de L{i}, con i = posición en lineas.npz.
# L0-L4 se refieren a las líneas del magnetograma más cercano a las 09:12 (20180825_091043).
LINE_COLORS = ("#3b8eea", "#e8590c", "#2ca25f", "#d264b6", "#8c7a00")
