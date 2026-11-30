# Notas de alumnos

"""
Usa: diccionarios con listas, funciones, bucle con menú, validaciones
DATOS.

El curso se guarda en un diccionario donde cada alumno tiene su lista de notas: Ana con 7, 9 y 8;
Luis con 4, 5 y 6; y Sofía con 10, 9 y 10. Menú que se repite hasta salir: 1) ver resumen, 2)
agregar una nota a un alumno, 3) salir.
REGLAS
• Una función recibe una lista de notas y devuelve el promedio.
• Otra función recibe un promedio y devuelve el estado: "Promocionado" (7 o más), "Regular" (de
4 a menos de 7) o "Libre" (menos de 4).
• El resumen muestra, por cada alumno, el nombre, el promedio con 1 decimal y el estado. Al
final, el mejor promedio y de quién es.
• Al agregar una nota se pide el nombre del alumno y la nota. Si el alumno no existe: "Alumno
inexistente". Si la nota no está entre 1 y 10: "Nota inválida".
"""
curso = {"ana": [7, 9, 8], "Luis": [4, 5, 6], "Sofia": [10, 9, 10], "Matias": [2, 3, 5]}


def menu():
    print("***** Sistema de gestion de Alumnos *****")
    print("1. Ver resumen")
    print("2. Agregar una nota a un alumno")
    print("3. Salir")
    print("")


def promedio(lista_notas):
    promedio = 0
    for nota in lista_notas:
        promedio += nota
    promedio /= len(lista_notas)
    return promedio


def mejor_promedio(promedio):
    promedio_mas_alto = 0
    for nota in promedio:
        if nota > promedio_mas_alto:
            promedio_mas_alto = nota


def estado_promedio(promedio):
    if promedio >= 7:
        return "Promocionado"
    elif promedio >= 4:
        return "Regular"
    else:
        return "Libre"


def agregar_nota(nombre_alumno):
    nombre_alumno = nombre_alumno.lower()
    if nombre_alumno in curso:
        try:
            nota = int(input("Ingrese la nota del alumno: "))
        except ValueError:
            print("Nota inválida")
            return

        if 1 <= nota <= 10:
            curso[nombre_alumno].append(nota)
        else:
            print("Nota inválida")
    else:
        print("Alumno inexistente")


while True:
    menu()
    try:
        opcion_menu = int(input("Ingrese una opción para continuar: "))
    except ValueError:
        print("Ingrese un número válido")
        continue

    if opcion_menu == 3:
        exit()

    if opcion_menu == 1:
        promedio_mas_alto = 0
        nombre = ""

        for nom_al in curso:
            print(f"El promedio de {nom_al} es: {promedio(curso[nom_al]):.1f} y esta en condición de Alumno {estado_promedio(promedio(curso[nom_al]))}")
            if promedio(curso[nom_al]) > promedio_mas_alto:
                promedio_mas_alto = promedio(curso[nom_al])
                nombre = nom_al

        print("")
        print(f"El promedio mas alto es {promedio_mas_alto:.2f} y pertenece al alumno {nombre}")
        print("")

    elif opcion_menu == 2:
        agregar_nota(input("Ingrese el nombre del alumno: "))