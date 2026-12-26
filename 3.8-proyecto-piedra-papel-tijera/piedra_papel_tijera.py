import random

victorias = 0
derrotas = 0
empates = 0

print("Piedra, papel o tijera. Escribe salir para terminar.")

while True:
    jugada = input("Tu jugada: ").strip().lower()
    if jugada == "salir":
        break
    if jugada != "piedra" and jugada != "papel" and jugada != "tijera":
        print("Esa jugada no existe.")
        continue

    # la computadora elige: 1 es piedra, 2 es papel y 3 es tijera
    numero = random.randint(1, 3)
    if numero == 1:
        compu = "piedra"
    elif numero == 2:
        compu = "papel"
    else:
        compu = "tijera"
    print(f"La computadora eligió {compu}.")

    gana_piedra = jugada == "piedra" and compu == "tijera"
    gana_papel = jugada == "papel" and compu == "piedra"
    gana_tijera = jugada == "tijera" and compu == "papel"

    if jugada == compu:
        print("Empate.")
        empates += 1
    elif gana_piedra or gana_papel or gana_tijera:
        print("¡Ganaste esta ronda!")
        victorias += 1
    else:
        print("Gana la computadora.")
        derrotas += 1

    print(f"Tú {victorias}, computadora {derrotas}, empates {empates}")

print("Gracias por jugar.")
