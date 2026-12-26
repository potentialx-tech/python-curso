import pytest

from validador import clave_segura, es_valido, valida_formulario

CORREOS_BUENOS = ["ana@correo.com", "luis.perez@empresa.com.mx"]
CORREOS_MALOS = ["ana@", "ana@correo", "ana correo.com"]
TELEFONOS_BUENOS = ["5512345678", "55 1234 5678", "55-1234-5678"]


@pytest.mark.parametrize("correo", CORREOS_BUENOS)
def test_correo_bueno(correo):
    assert es_valido("correo", correo)


@pytest.mark.parametrize("correo", CORREOS_MALOS)
def test_correo_malo(correo):
    assert not es_valido("correo", correo)


@pytest.mark.parametrize("telefono", TELEFONOS_BUENOS)
def test_telefono_bueno(telefono):
    assert es_valido("telefono", telefono)


def test_clave():
    assert clave_segura("Python123")
    assert not clave_segura("python123")
    assert not clave_segura("Py1")


def test_formulario_completo():
    formulario = {"correo": "ana@", "codigo_postal": "06600"}
    errores = valida_formulario(formulario)
    assert errores == ["correo: «ana@» no es válido"]
