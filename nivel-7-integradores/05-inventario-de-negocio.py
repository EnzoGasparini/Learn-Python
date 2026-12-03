# Inventario de negocio

"""
DATOS
Datos fijos, escritos en el código: los precios (Mouse $15000, Teclado $25000 y Monitor
$120000) y el stock (Mouse 10, Teclado 3 y Monitor 4), cada uno en un diccionario con los
mismos nombres. Menú: 1) ver inventario, 2) vender, 3) reponer, 4) ver productos con stock bajo,
5) salir.
REGLAS
• Ver inventario muestra el nombre, el precio y el stock de cada producto.listo
• Vender pide el producto y la cantidad. Si el producto no existe: "Producto inexistente". Si la
cantidad es 0 o negativa: "Cantidad inválida". Si supera el stock: "Stock insuficiente".S itodo
está bien, muestra el total de la venta y descuenta el stock.
• Reponer pide el producto y la cantidad (mayor a 0) y la suma al stock, con los mismos avisos.
• Stock bajo muestra los productos con menos de 5 unidades.
• Cada opción va en su propia función.
"""


precios = {"Mouse": 15000, "Teclado": 25000, "Monitor": 120000}
stock = {"Mouse": 10, "Teclado": 3, "Monitor": 4}


def menu():
    print("***** Menu de opciones *****")
    print("1. Ver Inventario")
    print("2. Vender")
    print("3. Reponer")
    print("4. Ver productos con bajo stock")
    print("5. Salir")
    print("")


def ver_inventario(precios, stock):
    for precio in precios.items():
        print(f"Producto: {precio[0]}, Precio: ${precio[1]}, Stock: {stock[precio[0]]}")


def vender(precios, stock):
    producto = input("Producto: ").lower()

    while True:
        try:
            cantidad = int(input("Cantidad de productos: "))
            break
        except ValueError:
            print("Tiene que ingresar números")

    total_venta = 0

    for nombre in precios:
        if producto == nombre.lower():
            producto = nombre
            break

    if producto in precios and producto in stock:
        if cantidad > 0:
            if cantidad <= stock[producto]:
                stock[producto] -= cantidad
                total_venta += precios[producto] * cantidad
                print("Venta realizada con éxito.")
                print(f"Total de venta: ${total_venta}")
            else:
                print("Stock insuficiente")
        else:
            print("Cantidad inválida")
    else:
        print("Producto inexistente")


def reponer(precios, stock):
    producto = input("Producto: ").lower()

    while True:
        try:
            cantidad = int(input("Cantidad de productos: "))
            break
        except ValueError:
            print("Debe ingresar un numero")

    for nombre in precios:
        if producto == nombre.lower():
            producto = nombre
            break

    if producto in precios and producto in stock:
        if cantidad > 0:
            stock[producto] += cantidad
            print("Se han cargado los productos al stock")
        else:
            print("Cantidad inválida")
    else:
        print("Producto inexistente")


def low_stock(stock):
    for producto in stock:
        if stock[producto] < 5:
            print(f"El producto {producto} tiene un stock bajo de {stock[producto]} items en deposito.")


while True:
    menu()

    while True:
        try:
            eleccion_menu = int(input("Elija una opción para continuar: "))
            break
        except ValueError:
            print("Debe ingresar un numero")

    if eleccion_menu == 5:
        break
    elif eleccion_menu == 1:
        ver_inventario(precios, stock)
    elif eleccion_menu == 2:
        vender(precios, stock)
    elif eleccion_menu == 3:
        reponer(precios, stock)
    elif eleccion_menu == 4:
        low_stock(stock)
    else:
        print("Opción invalida")

