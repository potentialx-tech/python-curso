# Medir antes de optimizar: timeit
import timeit

numeros = list(range(10_000))
conjunto = set(numeros)

t_lista = timeit.timeit(lambda: 9_999 in numeros, number=1_000)
t_set = timeit.timeit(lambda: 9_999 in conjunto, number=1_000)
print(f"Buscar en la lista: {t_lista:.4f} s")
print(f"Buscar en el set:   {t_set:.4f} s")
