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

