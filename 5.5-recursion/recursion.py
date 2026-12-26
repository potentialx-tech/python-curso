# Recursión: una función que se llama a sí misma
def cuenta_regresiva(n):
    if n == 0:
        print("¡Despegue!")
        return
    print(n)
    cuenta_regresiva(n - 1)


cuenta_regresiva(3)


def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)


print("5! =", factorial(5))


def contar_archivos(carpeta):
    total = 0
    for elemento in carpeta:
        if isinstance(elemento, list):
            total += contar_archivos(elemento)
        else:
            total += 1
    return total


mis_cosas = ["a.txt", ["b.jpg", "c.jpg"], [["d.py", "e.py"], "f.txt"]]
print("Archivos:", contar_archivos(mis_cosas))
