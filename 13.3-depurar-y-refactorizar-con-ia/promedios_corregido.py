# Promedio de calificaciones por alumno, leído de un archivo


def leer_promedios(ruta):
    sumas = {}
    cuentas = {}
    with open(ruta, encoding="utf-8") as archivo:
        for numero, renglon in enumerate(archivo, start=1):
            nombre, calificacion = renglon.strip().split(",")
            if calificacion == "":
                print(f"Renglón {numero}: {nombre} sin calificación, lo salto")
                continue
            sumas[nombre] = sumas.get(nombre, 0) + int(calificacion)
            cuentas[nombre] = cuentas.get(nombre, 0) + 1
    return {nombre: sumas[nombre] / cuentas[nombre] for nombre in sumas}


print(leer_promedios("calificaciones.txt"))
