import pytest

from precios import precio_final


def test_sin_descuento():
    assert precio_final(200, 0) == 200


def test_diez_por_ciento():
    assert precio_final(200, 10) == 180


def test_redondea_a_centavos():
    assert precio_final(19.99, 15) == 16.99


def test_descuento_invalido():
    with pytest.raises(ValueError):
        precio_final(100, 120)
