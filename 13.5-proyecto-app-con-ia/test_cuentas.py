import pytest

from cuentas import Gasto, calcular_saldos, formato, liquidar, repartir


def test_repartir_exacto():
    assert repartir(300, 3) == [100, 100, 100]


def test_repartir_con_sobrante():
    assert repartir(100, 3) == [34, 33, 33]


def test_saldos_de_un_gasto():
    gastos = [Gasto("Tacos", "Ana", 300, ["Ana", "Beto", "Caro"])]
    assert calcular_saldos(gastos) == {"Ana": 200, "Beto": -100, "Caro": -100}


def test_los_saldos_siempre_suman_cero():
    gastos = [
        Gasto("Pizza", "Ana", 10000, ["Ana", "Beto", "Caro"]),
        Gasto("Taxi", "Beto", 7001, ["Beto", "Caro"]),
    ]
    assert sum(calcular_saldos(gastos).values()) == 0


def test_liquidar_un_gasto():
    saldos = {"Ana": 200, "Beto": -100, "Caro": -100}
    assert liquidar(saldos) == [("Beto", "Ana", 100), ("Caro", "Ana", 100)]


def test_liquidar_deja_todo_en_cero():
    saldos = {"Ana": 500, "Beto": -300, "Caro": 100, "Dani": -300}
    pagos = liquidar(saldos)
    for deudor, acreedor, centavos in pagos:
        saldos[deudor] += centavos
        saldos[acreedor] -= centavos
    assert all(saldo == 0 for saldo in saldos.values())


def test_gasto_sin_personas():
    with pytest.raises(ValueError):
        Gasto("Nada", "Ana", 100, [])


def test_gasto_con_monto_cero():
    with pytest.raises(ValueError):
        Gasto("Nada", "Ana", 0, ["Ana"])


def test_formato():
    assert formato(1234) == "$12.34"
    assert formato(5) == "$0.05"
    assert formato(-5334) == "-$53.34"
