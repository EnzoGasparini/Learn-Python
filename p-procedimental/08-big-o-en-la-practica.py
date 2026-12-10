# Big-O en la práctica

"""
Objetivo: medir la diferencia entre O(n) y O(1), en lugar de creerla. Elegir bien la estructura de
datos (lista, diccionario o set) es una decisión de backend de todos los días.
DATOS
nombres = [f"usuario{i}" for i in range(1_000_000)] y el mismo contenido en un set.
REGLAS
• Usá import time y time.perf_counter() para medir cuánto tarda buscar "usuario999999" con in
en la lista y en el set.
QUÉ MUESTRA
Los dos tiempos y cuántas veces más rápido fue el set.
PENSÁ
¿Por qué buscar "usuario0" en la lista es casi igual de rápido que en el set? ¿Qué te dice eso
sobre "el peor caso"?
"""

