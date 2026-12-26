import re

PATRONES = {
    "correo": r"[\w.-]+@[\w.-]+\.[a-z]{2,}",
    "telefono": r"\d{10}",
    "codigo_postal": r"\d{5}",
}


def es_valido(campo, valor):
    if campo == "telefono":
        valor = re.sub(r"[ -]", "", valor)
    return re.fullmatch(PATRONES[campo], valor) is not None


def clave_segura(clave):
    if len(clave) < 8:
        return False
    tiene_numero = re.search(r"\d", clave) is not None
    tiene_mayuscula = re.search(r"[A-Z]", clave) is not None
    return tiene_numero and tiene_mayuscula


def valida_formulario(formulario):
    errores = []
    for campo, valor in formulario.items():
        if campo == "clave":
            bien = clave_segura(valor)
        else:
            bien = es_valido(campo, valor)
        if not bien:
            errores.append(f"{campo}: «{valor}» no es válido")
    return errores


if __name__ == "__main__":
    formulario = {
        "correo": "ana@correo",
        "telefono": "55 1234 5678",
        "codigo_postal": "0640",
        "clave": "python123",
    }
    for error in valida_formulario(formulario):
        print(error)
