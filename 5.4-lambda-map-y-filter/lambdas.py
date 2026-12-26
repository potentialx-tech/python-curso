# Funciones lambda, map y filter
numeros = [3, 8, 1, 6, 10, 7]

dobles = list(map(lambda n: n * 2, numeros))
pares = list(filter(lambda n: n % 2 == 0, numeros))
print("Dobles:", dobles)
print("Pares:", pares)

textos = ["4", "15", "8"]
enteros = list(map(int, textos))
print("Suma:", sum(enteros))

alumnos = [("Ana", 9.5), ("Luis", 7.0), ("Sofía", 8.8)]
ranking = sorted(alumnos, key=lambda alumno: alumno[1], reverse=True)
print("Ranking:", ranking)
mejor = max(alumnos, key=lambda alumno: alumno[1])
print("Mejor:", mejor[0])
