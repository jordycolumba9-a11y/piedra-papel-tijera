import random

# Lista con las jugadas posibles
opciones = ["Piedra", "Papel", "Tijera"]


# Muestra el menú principal
def mostrarMenu():
    print()
    print("1. Jugar una ronda")
    print("2. Ver marcador")
    print("3. Salir")


# Compara las jugadas y devuelve quién gana
def decidirGanador(jugador, computador):
    if jugador == computador:
        print("Empate..")
        return "empate"
    elif (jugador == 1 and computador == 3) or (jugador == 2 and computador == 1) or (jugador == 3 and computador == 2):
        print("Ganaste esta ronda..")
        return "jugador"
    else:
        print("Gana el computador esta ronda..")
        return "computador"


# Muestra los puntos
def mostrarMarcador(puntosJugador, puntosPc):
    print("Marcador - Jugador:", puntosJugador, "| Computador:", puntosPc)


# Programa principal
print("=== PIEDRA, PAPEL O TIJERA ===")
puntosJugador = 0
puntosPc = 0
opcion = ""

while opcion != "3":
    mostrarMenu()
    opcion = input("Ingrese una opción: ")

    if opcion == "1":
        # Datos de Entrada
        jugada = input("Elige 1=Piedra, 2=Papel, 3=Tijera: ")

        # Se repite hasta que la jugada sea válida
        while jugada not in ["1", "2", "3"]:
            jugada = input("Jugada no válida. Ingrese 1, 2 o 3: ")

        jugador = int(jugada)
        computador = random.randint(1, 3)
        print("Tú elegiste:", opciones[jugador - 1])
        print("El computador eligió:", opciones[computador - 1])

        ganador = decidirGanador(jugador, computador)
        if ganador == "jugador":
            puntosJugador = puntosJugador + 1
        elif ganador == "computador":
            puntosPc = puntosPc + 1

        mostrarMarcador(puntosJugador, puntosPc)

    elif opcion == "2":
        mostrarMarcador(puntosJugador, puntosPc)

    elif opcion == "3":
        print("Marcador final:")
        mostrarMarcador(puntosJugador, puntosPc)
        print("¡Gracias por jugar!")

    else:
        print("Opción no válida..")