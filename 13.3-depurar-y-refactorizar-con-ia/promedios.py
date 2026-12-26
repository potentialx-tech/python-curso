# Promedio de calificaciones por alumno, leído de un archivo


def leer_promedios(ruta):
    sumas = {}
    cuentas = {}
    with open(ruta, encoding="utf-8") as archivo:
        for renglon in archivo:
            nombre, calificacion = renglon.strip().split(",")
            sumas[nombre] = sumas.get(nombre, 0) + int(calificacion)
            cuentas[nombre] = cuentas.get(nombre, 0) + 1
    return {nombre: sumas[nombre] / cuentas[nombre] for nombre in sumas}


print(leer_promedios("calificaciones.txt"))
