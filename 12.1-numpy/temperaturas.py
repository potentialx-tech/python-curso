import numpy as np

# Temperaturas máximas de una semana, en °C
semana = [22, 25, 31, 28, 33, 30, 24]
print(semana * 2)

temps = np.array(semana)
print(temps * 2)

fahrenheit = temps * 9 / 5 + 32
print(fahrenheit)

print("Promedio:", round(temps.mean(), 1))
dias = np.array(["lun", "mar", "mié", "jue", "vie", "sáb", "dom"])
print("Día más caluroso:", dias[temps.argmax()])

calurosos = temps > 28
print(calurosos)
print(dias[calurosos])

# Tres ciudades, la misma semana
ciudades = np.array([
    [22, 25, 31, 28, 33, 30, 24],
    [15, 17, 16, 19, 21, 20, 18],
    [28, 29, 30, 31, 30, 29, 28],
])
print(ciudades.shape)
print(ciudades.mean(axis=1).round(1))
print(ciudades.max(axis=0))

# Del 1 al millón
millon = np.arange(1, 1_000_001)
print(millon.sum())
