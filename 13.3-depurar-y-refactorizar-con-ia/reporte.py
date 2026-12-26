# Arma un reporte de texto con los promedios


def armar_reporte(d):
    t = ""
    for k in d:
        if d[k] >= 9:
            t = t + k + ": " + str(d[k]) + " (excelente)\n"
        elif d[k] >= 7:
            t = t + k + ": " + str(d[k]) + " (aprobado)\n"
        else:
            t = t + k + ": " + str(d[k]) + " (reprobado)\n"
    return t


print(armar_reporte({"Ana": 9.5, "Luis": 7.5, "Marta": 6.0}), end="")
