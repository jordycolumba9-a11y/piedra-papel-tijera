import random

# Marcador inicial (igual que en el diagrama)
puntos_jugador = 0
puntos_pc = 0
seguir = "s"

print("=== PIEDRA, PAPEL O TIJERA ===")
print()

# Bucle principal: repite rondas hasta que el jugador escriba "n"
while seguir != "n":
    # El jugador elige: 1 = Piedra, 2 = Papel, 3 = Tijera
    jugador = int(input("Elige: 1=Piedra, 2=Papel, 3=Tijera: "))

    # El computador elige al azar entre 1 y 3
    computador = random.randint(1, 3)

    # Decisión: empate, gana el jugador o gana el computador
    if jugador == computador:
        print("Empate")
    elif (jugador == 1 and computador == 3) or (jugador == 2 and computador == 1) or (jugador == 3 and computador == 2):
        puntos_jugador = puntos_jugador + 1
        print("Ganaste esta ronda")
    else:
        puntos_pc = puntos_pc + 1
        print("Gana el computador esta ronda")

    # Se muestra el marcador y se pregunta si sigue otra ronda
    print("Marcador - Jugador:", puntos_jugador, "| Computador:", puntos_pc)
    seguir = input("¿Jugar otra ronda? (s/n): ").lower()
