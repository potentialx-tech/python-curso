# Arma un reporte de texto con los promedios


def nivel(promedio):
    if promedio >= 9:
        return "excelente"
    if promedio >= 7:
        return "aprobado"
    return "reprobado"


def armar_reporte(promedios):
    renglones = [
        f"{nombre}: {promedio} ({nivel(promedio)})"
        for nombre, promedio in promedios.items()
    ]
    return "\n".join(renglones)


print(armar_reporte({"Ana": 9.5, "Luis": 7.5, "Marta": 6.0}), end="")
