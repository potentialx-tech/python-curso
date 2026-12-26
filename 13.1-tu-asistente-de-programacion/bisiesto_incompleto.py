# Regresa True si el año es bisiesto
def es_bisiesto(anio):
    return anio % 4 == 0


for anio in [2023, 2024, 1900, 2000]:
    print(anio, es_bisiesto(anio))
