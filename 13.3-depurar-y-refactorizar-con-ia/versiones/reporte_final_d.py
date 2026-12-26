# Arma un reporte de texto con los promedios

UMBRAL_EXCELENTE = 9
UMBRAL_APROBADO = 7


def clasificar(promedio):
    """Devuelve la etiqueta que corresponde a un promedio."""
    if promedio >= UMBRAL_EXCELENTE:
        return "excelente"
    if promedio >= UMBRAL_APROBADO:
        return "aprobado"
    return "reprobado"


def armar_reporte(d):
    """Devuelve una línea 'nombre: promedio (etiqueta)' por alumno."""
    promedios = d
    lineas = [
        f"{nombre}: {promedio} ({clasificar(promedio)})\n"
        for nombre, promedio in promedios.items()
    ]
    return "".join(lineas)


print(armar_reporte({"Ana": 9.5, "Luis": 7.5, "Marta": 6.0}), end="")
