def precio_final(precio, porcentaje):
    if not 0 <= porcentaje <= 100:
        raise ValueError("El descuento va de 0 a 100")
    total = precio * (1 - porcentaje / 100)
    return round(total, 2)
