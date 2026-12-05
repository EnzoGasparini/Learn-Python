# Pares o nones al mejor de 5

"""
Usa: funciones, bucle, validaciones, condicionales
DATOS
Dos jugadores ingresan su nombre. El jugador 1 elige si juega a "pares" o a "nones" y el
jugador 2 se queda con la otra opción. En cada ronda cada uno saca entre 0 y 5 dedos. Si la
suma es par gana el que eligió pares, si es impar gana el que eligió nones. Gana el primero que
llega a 3 rondas ganadas.
REGLAS
• Una función recibe los dedos de los dos jugadores y la elección del jugador 1, y devuelve 1 si
gana el jugador 1 o 2 si gana el jugador 2.
• La elección de pares o nones tiene que ser válida (sin importar mayúsculas). Si no lo es, se
avisa y se vuelve a pedir.
• Si alguien ingresa algo que no es un número, o un número fuera del rango 0 a 5, se avisa y se
vuelve a pedir ese dato sin perder la ronda.
• Los nombres no pueden estar vacíos.
• Después de cada ronda, mostrá la suma, quién ganó la ronda y el marcador.
QUÉ MUESTRA
Al terminar: "Gana [nombre] por X a Y".
"""


rondas_para_ganar = 3


def pedir_nombre(numero):
    while True:
        nombre = input(f"Nombre del jugador {numero}: ").strip()
        if nombre != "":
            return nombre
        print("El nombre no puede estar vacío")


def pedir_eleccion(nombre):
    while True:
        eleccion = input(f"{nombre}, ¿jugás a pares o a nones?: ").lower().strip()
        if eleccion == "pares" or eleccion == "nones":
            return eleccion
        print("Opción inválida, tenés que escribir pares o nones")


def pedir_dedos(nombre):
    while True:
        try:
            dedos = int(input(f"{nombre}, ¿cuántos dedos sacás? (0 a 5): "))
        except ValueError:
            print("Tenés que ingresar un número")
            continue

        if 0 <= dedos <= 5:
            return dedos
        print("El número tiene que estar entre 0 y 5")


def ganador_ronda(dedos_1, dedos_2, eleccion_1):
    suma = dedos_1 + dedos_2

    if suma % 2 == 0:
        resultado = "pares"
    else:
        resultado = "nones"

    if resultado == eleccion_1:
        return 1
    else:
        return 2


def mostrar_marcador(jugador_1, jugador_2, puntos_1, puntos_2):
    print(f"Marcador: {jugador_1} {puntos_1} - {puntos_2} {jugador_2}")
    print("")


jugador_1 = pedir_nombre(1)
jugador_2 = pedir_nombre(2)

eleccion_1 = pedir_eleccion(jugador_1)

if eleccion_1 == "pares":
    eleccion_2 = "nones"
else:
    eleccion_2 = "pares"

print(f"{jugador_1} juega a {eleccion_1} y {jugador_2} juega a {eleccion_2}")
print("")

puntos_1 = 0
puntos_2 = 0
ronda = 1

while puntos_1 < rondas_para_ganar and puntos_2 < rondas_para_ganar:
    print(f"***** Ronda {ronda} *****")
    dedos_1 = pedir_dedos(jugador_1)
    dedos_2 = pedir_dedos(jugador_2)

    resultado = ganador_ronda(dedos_1, dedos_2, eleccion_1)
    suma = dedos_1 + dedos_2

    if resultado == 1:
        puntos_1 += 1
        print(f"Suma {suma}, gana la ronda {jugador_1}")
    else:
        puntos_2 += 1
        print(f"Suma {suma}, gana la ronda {jugador_2}")

    mostrar_marcador(jugador_1, jugador_2, puntos_1, puntos_2)
    ronda += 1

if puntos_1 == rondas_para_ganar:
    print(f"Gana {jugador_1} por {puntos_1} a {puntos_2}")
else:
    print(f"Gana {jugador_2} por {puntos_2} a {puntos_1}")
