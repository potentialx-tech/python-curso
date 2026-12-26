# Funciones para trabajar con calificaciones

APROBATORIA = 6


def promedio(notas):
    return sum(notas) / len(notas)


def aprobo(nota):
    return nota >= APROBATORIA


if __name__ == "__main__":
    print("Prueba:", promedio([10, 8]))
