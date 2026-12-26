# un color en RGB: rojo, verde y azul, del 0 al 255
naranja = (255, 165, 0)
print(naranja)
print(naranja[0])
print(len(naranja))

# desempacar: un nombre para cada valor
rojo, verde, azul = naranja
print(f"rojo {rojo}, verde {verde}, azul {azul}")

# intercambiar dos variables
a = 1
b = 2
a, b = b, a
print(a, b)

# la trampa de la tupla de un solo valor
solo = (5)
print(type(solo))
solo = (5,)
print(type(solo))
