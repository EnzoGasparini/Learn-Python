# Piedra, papel o tijera al mejor de 3

"""
Usa: funciones, bucle, validaciones, condicionales
DATOS
Dos jugadores ingresan su nombre y juegan rondas. En cada ronda cada uno elige piedra, papel
o tijera. Gana el primero que llega a 2 rondas ganadas.
REGLAS
• Una función recibe las dos jugadas y devuelve 0 si empatan, 1 si gana el jugador 1 o 2 si gana
el jugador 2.
• Si alguien ingresa una jugada inválida, se avisa y esa ronda se repite sin sumar nada.
• Los empates no suman puntos y la partida sigue.
• Después de cada ronda, mostrá el marcador.
QUÉ MUESTRA
Al terminar: "Gana [nombre] por X a Y".
EJEMPLO
Ronda 1: piedra contra tijera, gana el jugador 1 (1 a 0). Ronda 2: papel contra papel, empate
(sigue 1 a 0). Ronda 3: tijera contra piedra, gana el jugador 2 (1 a 1). Ronda 4: papel contra
piedra, gana el jugador 1: "Gana [jugador 1] por 2 a 1".
"""


jugadas_validas = ["piedra", "papel", "tijera"]


def ganador_ronda(jugada_1, jugada_2):
    if jugada_1 == jugada_2:
        return 0
    elif (jugada_1 == "piedra" and jugada_2 == "tijera") or \
            (jugada_1 == "papel" and jugada_2 == "piedra") or \
            (jugada_1 == "tijera" and jugada_2 == "papel"):
        return 1
    else:
        return 2


def mostrar_marcador(jugador_1, jugador_2, puntos_1, puntos_2):
    print(f"Marcador: {jugador_1} {puntos_1} - {puntos_2} {jugador_2}")
    print("")


def pedir_nombre(numero):
    while True:
        nombre = input(f"Nombre del jugador {numero}: ").strip()
        if nombre != "":
            return nombre
        print("El nombre no puede estar vacío")


jugador_1 = pedir_nombre(1)
jugador_2 = pedir_nombre(2)

puntos_1 = 0
puntos_2 = 0
ronda = 1

while puntos_1 < 2 and puntos_2 < 2:
    print(f"***** Ronda {ronda} *****")
    jugada_1 = input(f"{jugador_1}, elegí piedra, papel o tijera: ").lower().strip()
    jugada_2 = input(f"{jugador_2}, elegí piedra, papel o tijera: ").lower().strip()

    if jugada_1 not in jugadas_validas or jugada_2 not in jugadas_validas:
        print("Jugada inválida, solo se puede elegir piedra, papel o tijera. Se repite la ronda")
        print("")
        continue

    resultado = ganador_ronda(jugada_1, jugada_2)

    if resultado == 0:
        print("Empate")
    elif resultado == 1:
        puntos_1 += 1
        print(f"Gana la ronda {jugador_1}")
    else:
        puntos_2 += 1
        print(f"Gana la ronda {jugador_2}")

    mostrar_marcador(jugador_1, jugador_2, puntos_1, puntos_2)
    ronda += 1

if puntos_1 == 2:
    print(f"Gana {jugador_1} por {puntos_1} a {puntos_2}")
else:
    print(f"Gana {jugador_2} por {puntos_2} a {puntos_1}")
