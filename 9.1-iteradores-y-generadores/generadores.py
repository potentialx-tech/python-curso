# Lo que hace un for por dentro
colores = ["rojo", "verde", "azul"]
iterador = iter(colores)

print(next(iterador))
print(next(iterador))
print(next(iterador))


# Un generador: una función que se pausa en cada yield
def cuenta_regresiva(n):
    print("Arranca la cuenta")
    while n > 0:
        yield n
        n -= 1
    print("¡Despegue!")


for numero in cuenta_regresiva(3):
    print(numero)
