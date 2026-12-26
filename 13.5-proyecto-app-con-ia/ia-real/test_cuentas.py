import pytest

from cuentas import repartir, calcular_saldos, liquidar, formato


def gasto(pagador, centavos, personas, descripcion="cena"):
    return {
        "descripcion": descripcion,
        "pagador": pagador,
        "centavos": centavos,
        "personas": personas,
    }


def aplicar_pagos(saldos, pagos):
    """Aplica los pagos a los saldos y devuelve el resultado."""
    resultado = dict(saldos)
    for quien_paga, a_quien, centavos in pagos:
        resultado[quien_paga] += centavos  # el deudor se acerca a cero
        resultado[a_quien] -= centavos     # el acreedor cobra y baja su saldo
    return resultado


# ---------- repartir ----------

def test_repartir_division_exacta():
    assert repartir(300, ["Ana", "Beto", "Carla"]) == [100, 100, 100]


def test_repartir_sobra_un_centavo_va_a_la_primera():
    assert repartir(100, ["Ana", "Beto", "Carla"]) == [34, 33, 33]


def test_repartir_sobran_dos_centavos_van_a_las_dos_primeras():
    assert repartir(8, ["Ana", "Beto", "Carla"]) == [3, 3, 2]


def test_repartir_una_sola_persona():
    assert repartir(500, ["Ana"]) == [500]


def test_repartir_menos_centavos_que_personas():
    assert repartir(1, ["Ana", "Beto", "Carla"]) == [1, 0, 0]


@pytest.mark.parametrize("centavos, n", [(1, 1), (7, 3), (100, 3), (999, 7), (12345, 4)])
def test_repartir_suma_exacta_y_diferencia_maxima_de_uno(centavos, n):
    personas = [f"P{i}" for i in range(n)]
    partes = repartir(centavos, personas)
    assert len(partes) == n
    assert sum(partes) == centavos
    assert max(partes) - min(partes) <= 1


def test_repartir_sin_personas_es_error():
    with pytest.raises(ValueError):
        repartir(100, [])


@pytest.mark.parametrize("centavos", [0, -1, -500])
def test_repartir_monto_cero_o_negativo_es_error(centavos):
    with pytest.raises(ValueError):
        repartir(centavos, ["Ana", "Beto"])


# ---------- calcular_saldos ----------

def test_saldos_un_gasto_division_exacta():
    saldos = calcular_saldos([gasto("Ana", 300, ["Ana", "Beto", "Carla"])])
    assert saldos == {"Ana": 200, "Beto": -100, "Carla": -100}


def test_saldos_pagador_fuera_de_la_lista():
    saldos = calcular_saldos([gasto("Ana", 300, ["Beto", "Carla"])])
    assert saldos == {"Ana": 300, "Beto": -150, "Carla": -150}


def test_saldos_varios_gastos_con_saldo_cero():
    gastos = [
        gasto("Ana", 300, ["Ana", "Beto", "Carla"]),
        gasto("Beto", 200, ["Ana", "Beto"]),
    ]
    assert calcular_saldos(gastos) == {"Ana": 100, "Beto": 0, "Carla": -100}


def test_saldos_con_centavos_sobrantes():
    saldos = calcular_saldos([gasto("Ana", 100, ["Ana", "Beto", "Carla"])])
    assert saldos == {"Ana": 66, "Beto": -33, "Carla": -33}


def test_saldos_siempre_suman_cero():
    gastos = [
        gasto("Ana", 1000, ["Ana", "Beto", "Carla"]),
        gasto("Carla", 777, ["Beto", "Carla", "Dani"]),
        gasto("Dani", 1, ["Ana", "Beto", "Carla", "Dani"]),
    ]
    assert sum(calcular_saldos(gastos).values()) == 0


def test_saldos_gasto_sin_personas_es_error():
    with pytest.raises(ValueError):
        calcular_saldos([gasto("Ana", 300, [])])


@pytest.mark.parametrize("centavos", [0, -300])
def test_saldos_gasto_con_monto_cero_o_negativo_es_error(centavos):
    with pytest.raises(ValueError):
        calcular_saldos([gasto("Ana", centavos, ["Ana", "Beto"])])


# ---------- liquidar ----------

def test_liquidar_sin_deudas_no_da_pagos():
    assert liquidar({"Ana": 0, "Beto": 0}) == []
    assert liquidar({}) == []


def test_liquidar_una_deuda():
    assert liquidar({"Ana": 500, "Beto": -500}) == [("Beto", "Ana", 500)]


def test_liquidar_un_centavo():
    assert liquidar({"Ana": 1, "Beto": -1}) == [("Beto", "Ana", 1)]


def test_liquidar_dos_deudores_a_un_acreedor():
    pagos = liquidar({"Ana": 1000, "Beto": -300, "Carla": -700})
    assert sorted(pagos) == sorted([("Beto", "Ana", 300), ("Carla", "Ana", 700)])


def test_liquidar_minimo_pagos_dos_grupos_que_se_cierran_solos():
    # {A, B} se cierran entre sí y {C, D} también: 4 personas - 2 grupos = 2 pagos
    pagos = liquidar({"A": 100, "B": -100, "C": 50, "D": -50})
    assert len(pagos) == 2


def test_liquidar_minimo_pagos_cinco_personas():
    # Grupos que se cierran: {Ana, Beto} y {Carla, Dani, Eva}: 5 - 2 = 3 pagos
    saldos = {"Ana": 50, "Beto": -50, "Carla": 30, "Dani": 20, "Eva": -50}
    assert len(liquidar(saldos)) == 3


@pytest.mark.parametrize("saldos", [
    {"Ana": 1000, "Beto": -300, "Carla": -700},
    {"A": 100, "B": -100, "C": 50, "D": -50},
    {"Ana": 50, "Beto": -50, "Carla": 30, "Dani": 20, "Eva": -50},
    {"X": 7, "Y": 3, "Z": -4, "W": -6},
])
def test_liquidar_deja_a_todos_en_cero(saldos):
    pagos = liquidar(saldos)
    assert aplicar_pagos(saldos, pagos) == {persona: 0 for persona in saldos}
    assert all(centavos > 0 for _, _, centavos in pagos)
    assert all(saldos[quien] < 0 and saldos[a_quien] > 0 for quien, a_quien, _ in pagos)


# ---------- formato ----------

@pytest.mark.parametrize("centavos, esperado", [
    (0, "$0.00"),
    (1, "$0.01"),
    (5, "$0.05"),
    (100, "$1.00"),
    (1234, "$12.34"),
    (100000, "$1000.00"),
    (-1, "-$0.01"),
    (-100, "-$1.00"),
    (-5334, "-$53.34"),
])
def test_formato(centavos, esperado):
    assert formato(centavos) == esperado
