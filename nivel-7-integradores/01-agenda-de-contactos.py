# Agenda de contactos

"""
DATOS
La agenda arranca vacía y guarda cada contacto con su nombre y su teléfono. Menú que se
repite hasta salir: 1) agregar contacto, 2) buscar contacto, 3) ver todos, 4) eliminar contacto, 5)
salir. Se pide el nombre y, al agregar, también el teléfono.
REGLAS
• Cada opción va en su propia función.
• Al agregar, si el nombre ya existe: "El contacto ya existe".
• El teléfono es válido si tiene solo números y al menos 8 dígitos. Si no: "Teléfono inválido".
• Al buscar o eliminar, si el nombre no existe: "Contacto no encontrado".
• Ver todos muestra una línea por contacto, numerada desde 1, o "La agenda está vacía".
• Si la opción del menú no existe: "Opción no válida".
"""

def menu():
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Ver contactos")
    print("4. Eliminar contacto")
    print("5. Salir")
    print("")

def agregar_contactos(nombre, telfono):
    if nombre.lower() in contactos:
        print("El contacto ya existe.")
    elif len(telfono) >= 8 and telfono.isdigit():
        contactos[nombre.lower()] = telfono
        print("Contacto agregado correctamente.")
    else:
        print("Teléfono inválido")


def buscar_contactos(dato):
    if dato.lower() in contactos:
        return dato, contactos[dato.lower()]
    for nombre, telefono in contactos.items():
        if dato == telefono:
            return nombre, telefono


def ver_contactos(agenda):
    contador = 0
    for nombre, telfono in contactos.items():
        contador += 1
        print(f"{contador}.Nombre: {nombre.title()}, Telefono: {telfono}")
def eliminar_contactos(dato):
    if dato.lower() in contactos:
        del contactos[dato.lower()]
        print("Contacto eliminado correctamente.")
    else:
        print("Contacto no encontrado")



contactos = {}

while True:
    menu()
    opcion_menu = int(input("Seleccione una opción para continuar: "))
    if opcion_menu == 5:
        break
    if opcion_menu == 1:
        agregar_contactos(input("Nombre: "), input("Telefono: "))
    elif opcion_menu == 2:
        contacto = buscar_contactos(input("Dato del contacto(Nombre o Telefono): "))
        if contacto is None:
            print("Contacto no encontrado")
        else:
            nombre_encontrado, telefono_encontrado = contacto
            print(f"{nombre_encontrado.title()}: {telefono_encontrado}")
    elif opcion_menu == 3:
        if contactos == {}:
            print("La agenda está vacía")
            continue
        ver_contactos(contactos)
    elif opcion_menu == 4:
        eliminar_contactos(input("Nombre: "))
    else:
        print("Opción no válida")
