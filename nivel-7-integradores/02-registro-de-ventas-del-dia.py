# Registro de ventas del dia

"""
DATOS
El cajero carga las ventas una por una. Por cada venta se pide el nombre del producto y el
monto. Cuando en lugar del producto escribe fin, termina la carga.
REGLAS
• Si el monto es 0 o negativo: "Monto inválido", y esa venta no se registra.
• fin tiene que valer con cualquier combinación de mayúsculas y minúsculas.
• Si no hubo ninguna venta: "No hubo ventas".
• Una función recibe los montos y devuelve el promedio.
• Resuélvelo recorriendo los datos, sin usar sum(), max() ni min().
QUÉ MUESTRA
Cantidad de ventas, total vendido, promedio por venta, la venta más alta con su producto, y
cuánto se vendió en total de cada producto.
"""

ventas = {}
montos_ventas = []
carga_finalizada = False


def menu():
    print("\n***** Menú de ventas *****")
    print("1. Agregar ventas")
    print("2. Cantidad de ventas")
    print("3. Total vendido")
    print("4. Promedio por venta")
    print("5. Venta más alta y producto")
    print("6. Total vendido por producto")


def realizar_venta(nombre, precio):
    if nombre in ventas:
        ventas[nombre]["monto"] += precio
        ventas[nombre]["cantidad"] += 1
    else:
        ventas[nombre] = {"monto": precio, "cantidad": 1}

    montos_ventas.append((nombre, precio))
    print("Venta realizada correctamente")


def total_vendido(lista_ventas):
    total = 0
    for producto in lista_ventas.values():
        total += producto["monto"]
    return total


def promedio(montos):
    if len(montos) == 0:
        return 0

    total = 0
    for nombre, monto in montos:
        total += monto
    return total / len(montos)


def venta_mas_alta(montos):
    producto_max = None
    monto_max = None

    for producto, monto in montos:
        if monto_max is None or monto > monto_max:
            producto_max = producto
            monto_max = monto

    return producto_max, monto_max


while True:
    menu()
    opcion_menu = input("Ingrese la opción del menú: ")

    if opcion_menu == "1":
        if carga_finalizada:
            print("La carga de ventas ya finalizó.")
            continue

        while True:
            nombre_producto = input(
                "Ingrese el nombre del producto (o 'fin' para terminar la carga): "
            )

            if nombre_producto.strip().lower() == "fin":
                carga_finalizada = True
                break

            precio_producto = int(input("Ingrese el monto de la venta: "))

            if precio_producto <= 0:
                print("Monto inválido")
            else:
                realizar_venta(nombre_producto, precio_producto)

    elif opcion_menu == "2":
        print(f"La cantidad de ventas es: {len(montos_ventas)}")

    elif opcion_menu == "3":
        if len(montos_ventas) == 0:
            print("No hubo ventas")
        else:
            print(f"El total vendido es: ${total_vendido(ventas):.2f}")

    elif opcion_menu == "4":
        if len(montos_ventas) == 0:
            print("No hubo ventas")
        else:
            print(f"El promedio por venta es: ${promedio(montos_ventas):.2f}")

    elif opcion_menu == "5":
        if len(montos_ventas) == 0:
            print("No hubo ventas")
        else:
            producto, monto = venta_mas_alta(montos_ventas)
            print(f"Producto: {producto}")
            print(f"Venta más alta: ${monto:.2f}")

    elif opcion_menu == "6":
        if len(montos_ventas) == 0:
            print("No hubo ventas")
        else:
            for producto, datos in ventas.items():
                print(
                    f"{producto}: {datos['cantidad']} ventas, "
                    f"${datos['monto']:.2f} en total"
                )

    else:
        print("Opción inválida")