import random

secreto = random.randint(1, 100)
print("Estoy pensando en un número del 1 al 100. Tienes 7 intentos.")

for intento in range(1, 8):
    numero = int(input(f"Intento {intento}: "))

    if numero < 1 or numero > 100:
        print("Ese número no está entre 1 y 100.")
        continue

    if numero < secreto:
        print("Más alto.")
    elif numero > secreto:
        print("Más bajo.")
    else:
        print(f"¡Lo adivinaste en {intento} intentos!")
        break
else:
    print(f"Se acabaron los intentos. Era el {secreto}.")
