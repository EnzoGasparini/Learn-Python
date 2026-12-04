# Turnos de consultorio

"""
El consultorio atiende en cuatro horarios: 9, 10, 11 y 12, guardados en una lista. Las reservas se
guardan en un diccionario donde la clave es el horario y el valor es el nombre del paciente. Menú:
1) ver turnos disponibles, 2) reservar, 3) cancelar, 4) ver reservas, 5) salir.
REGLAS
• Reservar pide el horario y el nombre. Si el horario no existe: "Horario inexistente". Si ya está
ocupado: "Horario ocupado". Si ese paciente ya tiene otro turno: "Esa persona ya tiene un
turno".
• Cancelar pide el horario. Si no hay reserva ahí: "No hay reserva en ese horario".
• Ver turnos disponibles muestra solo los horarios sin reserva. Si no queda ninguno: "No hay
turnos disponibles".
• Ver reservas muestra el horario y el paciente, recorriendo la lista de horarios para que salgan
en orden.
"""
horarios = [9, 10, 11, 12]
reservas = {}


def menu():
    print("***** MENU DE RESERVAS *****")
    print("1. Ver turnos disponibles")
    print("2. Reservar")
    print("3. Cancelar")
    print("4. Ver reservas")
    print("5. Salir")
    print("")


def ver_turnos_disponibles(horarios):
    for horario in horarios:
        if horario not in reservas:
            print(horario)


def reservar(horario, nombre):
    if horario in horarios:
        if horario not in reservas:
            reservas[horario] = nombre
            print("Turno reservado correctamente")
        elif horario in reservas:
            print("Horario ocupado")
    else:
        print("Horario inexistente")


def cancelar(horario):
    if horario in reservas.keys():
        del reservas[horario]
        print("El turno fue cancelado")
    else:
        print("No hay reserva en ese horario")


def ver_reservas(reservas):
    for horario in horarios:
        if horario in reservas:
            print(f"Horario: {horario}, reservado por: {reservas[horario]}")


while True:
    menu()
    while True:
        try:
            eleccion_menu = int(input("Ingrese el numero de elección: "))
            break
        except ValueError:
            print("Ingrese un numero valido")

    if eleccion_menu == 5:
        break
    elif eleccion_menu == 1:
        if len(reservas) == len(horarios):
            print("No hay turnos disponibles")

        else:
            ver_turnos_disponibles(horarios)
    elif eleccion_menu == 2:
        while True:
            try:
                horario_reserva = int(input("Ingrese el horario de la reserva: "))
                break
            except ValueError:
                print("Ingrese un numero valido")
        nombre_reserva = input("Ingrese el nombre de quien desea reservar: ")
        if nombre_reserva in reservas.values():
            print("Esa persona ya tiene un turno")
        else:
            reservar(horario_reserva, nombre_reserva)
    elif eleccion_menu == 3:
        while True:
            try:
                horario_cancelar = int(input("Ingrese el horario en que estaba reservado el turno: "))
                break
            except ValueError:
                print("Ingrese un numero valido")
        cancelar(horario_cancelar)
    elif eleccion_menu == 4:
        if reservas == {}:
            print("No hay reservas")
        else:
            ver_reservas(reservas)
    else:
        print("Seleccione una opción valida")