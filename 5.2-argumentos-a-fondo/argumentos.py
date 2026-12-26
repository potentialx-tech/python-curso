# Argumentos a fondo
def saludar(nombre, saludo="Hola"):
    print(f"{saludo}, {nombre}.")


saludar("Ana")
saludar("Luis", "Buenos días")
saludar(saludo="Qué tal", nombre="Sofía")


def promedio(*numeros):
    return sum(numeros) / len(numeros)


print(promedio(8, 9, 10))
print(promedio(7, 6))


def ficha(nombre, **datos):
    print(f"Ficha de {nombre}")
    for clave, valor in datos.items():
        print(f"  {clave}: {valor}")


ficha("Ana", edad=28, ciudad="Monterrey")
