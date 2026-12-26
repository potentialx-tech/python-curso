# Pruebas escritas ANTES de refactorizar: fijan lo que hoy hace armar_reporte
from reporte import armar_reporte


def test_los_tres_niveles():
    promedios = {"Ana": 9.5, "Luis": 7.5, "Marta": 6.0}
    esperado = (
        "Ana: 9.5 (excelente)\n"
        "Luis: 7.5 (aprobado)\n"
        "Marta: 6.0 (reprobado)\n"
    )
    assert armar_reporte(promedios) == esperado


def test_los_limites():
    assert armar_reporte({"Eva": 9}) == "Eva: 9 (excelente)\n"
    assert armar_reporte({"Eva": 7}) == "Eva: 7 (aprobado)\n"


def test_sin_alumnos():
    assert armar_reporte({}) == ""
