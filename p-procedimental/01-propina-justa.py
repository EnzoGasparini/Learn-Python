# Propina justa

"""
Objetivo: escribir funciones que devuelven y una sola que imprime. Calcular separado de mostrar:
en backend es obligatorio, una API devuelve datos, nunca imprime.
DATOS
El total de una cuenta, el porcentaje de propina y la cantidad de personas.
REGLAS
• Tres funciones: calcular_propina(total, porcentaje), calcular_por_persona(total, propina, personas)
y mostrar_resumen(...). Solo la última puede usar print.
QUÉ MUESTRA
La propina, el total con propina y cuánto paga cada uno.
EJEMPLO
Total 24000, 10%, 3 personas → propina $ 2.400, total $ 26.400, $ 8.800 cada uno.
PENSÁ
¿Qué pasa si personas es 0?
"""
cuenta = 10000
personas = 4
porcentaje = 20
def calcular_propina(cuenta, porcentaje):
    return cuenta * (porcentaje / 100)

propina = calcular_propina(cuenta, porcentaje)

def calcular_total(cuenta, propina):
    return cuenta + propina

total_con_propina = calcular_total(cuenta, propina)

def calcular_por_persona(total_con_propina, personas):
    if personas <= 0:
        return None
    else:
        return total_con_propina / personas

precio_por_persona = calcular_por_persona(total_con_propina, personas)


def mostrar_resumen(total_con_propina, propina, precio_por_persona):
    if precio_por_persona is None:
        print("El numero de personas es invalido")
    else:
        print(f"El total es: ${total_con_propina:.2f}, la propina es: ${propina:.2f}, y el precio por persona es: ${precio_por_persona:.2f}")

mostrar_resumen(total_con_propina, propina, precio_por_persona)



