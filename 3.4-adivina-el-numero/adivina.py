import random

# la computadora piensa un número del 1 al 100
secreto = random.randint(1, 100)
numero = 0
intentos = 0

print("Estoy pensando en un número del 1 al 100.")

while numero != secreto:
    numero = int(input("Tu número: "))
    intentos += 1

    if numero < secreto:
        print("Más alto.")
    elif numero > secreto:
        print("Más bajo.")
    else:
        print(f"¡Lo adivinaste en {intentos} intentos!")
