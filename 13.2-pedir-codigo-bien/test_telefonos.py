import pytest

from telefonos import normalizar_telefono


@pytest.mark.parametrize(
    "texto",
    ["(55) 1234-5678", "55.1234.5678", "+52 55 1234 5678", "5512345678"],
)
def test_formatos_validos(texto):
    assert normalizar_telefono(texto) == "55 1234 5678"


def test_muy_corto():
    with pytest.raises(ValueError):
        normalizar_telefono("1234")


# Las pruebas que agregas tú, después de leer el código
def test_vacio():
    with pytest.raises(ValueError):
        normalizar_telefono("")


def test_con_letras():
    with pytest.raises(ValueError):
        normalizar_telefono("55-1234-5678x")


def test_once_digitos():
    with pytest.raises(ValueError):
        normalizar_telefono("55 1234 56789")
