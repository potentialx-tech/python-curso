# Tu primera función
def saludar(nombre):
    print(f"¡Hola, {nombre}!")
    print("Qué gusto tenerte aquí.")


saludar("Ana")
saludar("Luis")


def area_rectangulo(base, altura):
    return base * altura


area = area_rectangulo(3, 4)
print("Área:", area)
print("El doble:", area * 2)
