import random

palabras = ["python", "ciclo", "lista", "tupla", "variable"]
secreta = random.choice(palabras)
usadas = set()
vidas = 6

print("¡Bienvenido al ahorcado! Tienes 6 vidas.")

while vidas > 0:
    # Armar el tablero: la letra si ya salió, un guion bajo si no
    tablero = ""
    for letra in secreta:
        if letra in usadas:
            tablero += letra + " "
        else:
            tablero += "_ "
    print(tablero)

    if "_" not in tablero:
        print("¡Ganaste! La palabra era", secreta)
        break

    intento = input("Letra: ").lower()

    if intento in usadas:
        print("Ya usaste esa letra.")
        continue
    usadas.add(intento)

    if intento in secreta:
        print("¡Sí está!")
    else:
        vidas -= 1
        print(f"No está. Vidas: {vidas}")
else:
    print("Te ahorcaron. La palabra era", secreta)
