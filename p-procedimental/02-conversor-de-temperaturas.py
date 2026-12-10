# Conversor de temperaturas sin repetir código

"""
Objetivo: aplicar DRY. Detectar código repetido y convertirlo en una función reutilizable.
DATOS
Una lista de temperaturas en Celsius: [12, 25, 31, -3, 0].
FÓRMULAS
• °F = °C × 9/5 + 32
• K = °C + 273.15 (para el PENSÁ)
REGLAS
• Una función celsius_a_fahrenheit(c) y un for.
QUÉ MUESTRA
Cada temperatura en °C y °F.
EJEMPLO
12 °C → 53.6 °F · 25 °C → 77 °F · 31 °C → 87.8 °F · -3 °C → 26.6 °F · 0 °C → 32 °F
PENSÁ
Si mañana hay que agregar Kelvin, ¿qué cambiás?
"""
temperaturas = [12, 25, 31, -3, 0]

def celsius_a_fahrenheit(c):
    return c * 9 / 5 + 32

for temperatura in temperaturas:
    print(f"{temperatura}°C → {celsius_a_fahrenheit(temperatura)}°F")