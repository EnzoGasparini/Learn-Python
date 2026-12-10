# Factura con DRY

"""
Objetivo: rehacer el ejemplo del video con procedimientos que se reutilizan entre sí. Es la
estructura de cualquier cálculo de negocio en backend (carritos, facturas, liquidaciones).
DATOS
Una lista de diccionarios {"item": ..., "precio": ...}.
REGLAS
• Una función calcula el subtotal, otra el impuesto (recibe el porcentaje), otra el total general,
y una sola función imprime todo.
• Ninguna función de cálculo puede usar print.
QUÉ MUESTRA
Subtotal, impuesto y total con 2 decimales.
"""
impuesto = 21

items = [
    {"item": "Café", "precio": 2500},
    {"item": "Medialuna", "precio": 1200},
    {"item": "Tostado", "precio": 4800},
    {"item": "Jugo de naranja", "precio": 3000},
]

def calcular_subtotal(items):
    subtotal = 0
    for item in items:
        subtotal += item["precio"]
    return subtotal

subtotal = calcular_subtotal(items)

def calcular_impuesto(subtotal, impuesto):
    return subtotal * (impuesto / 100)
monto_impuesto = calcular_impuesto(subtotal, impuesto)

def total_general(subtotal,monto_impuesto):
    return subtotal + monto_impuesto
precio_final = total_general(subtotal, monto_impuesto)

def resumen(items, subtotal, monto_impuesto,precio_final):
    for item in items:
        print(f"Producto: {item["item"]}, precio: {item["precio"]}")
    print("*"*40)
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Impuesto: ${monto_impuesto:.2f}")
    print("*" * 20)
    print(f"Total: ${precio_final:.2f}")

resumen(items, subtotal, monto_impuesto, precio_final)
