# Deja todos los teléfonos con el mismo formato: "55 1234 5678"


def normalizar_telefono(texto: str) -> str:
    """Regresa el teléfono con formato "55 1234 5678" o lanza ValueError."""
    permitidos = " -.()+"
    for caracter in texto:
        if not caracter.isdigit() and caracter not in permitidos:
            raise ValueError(
                f"Carácter no válido en el teléfono: {caracter!r}"
            )

    digitos = "".join(c for c in texto if c.isdigit())
    if len(digitos) == 12 and digitos.startswith("52"):
        digitos = digitos[2:]
    if len(digitos) != 10:
        raise ValueError(f"El teléfono debe tener 10 dígitos: {texto!r}")

    return f"{digitos[:2]} {digitos[2:6]} {digitos[6:]}"
