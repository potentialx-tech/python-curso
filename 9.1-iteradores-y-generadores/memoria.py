import sys

# Un millón de cuadrados: en una lista y en un generador
cuadrados_lista = [n * n for n in range(1_000_000)]
cuadrados_gen = (n * n for n in range(1_000_000))

print(sys.getsizeof(cuadrados_lista))
print(sys.getsizeof(cuadrados_gen))
print(sum(cuadrados_gen))
print(sum(cuadrados_gen))
