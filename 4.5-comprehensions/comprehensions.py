# Los cuadrados del 1 al 5, con un for de siempre
cuadrados = []
for n in range(1, 6):
    cuadrados.append(n * n)
print(cuadrados)

# Lo mismo, en una sola línea
cuadrados = [n * n for n in range(1, 6)]
print(cuadrados)

# Con filtro: solo los pares
pares = [n for n in range(1, 11) if n % 2 == 0]
print(pares)

# Limpiar nombres que llegaron mal escritos
nombres = ["  ana ", "LUIS", "sofía  "]
limpios = [nombre.strip().title() for nombre in nombres]
print(limpios)

# Un diccionario: cada nombre con su número de letras
letras = {nombre: len(nombre) for nombre in limpios}
print(letras)
