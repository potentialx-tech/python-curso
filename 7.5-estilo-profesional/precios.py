def calcular_total(precios: list[float], iva: float) -> float:
    t = 0.0
    for p in precios:
        t = t + p
    return t * (1 + iva)


def descuento(total: float, cupon: str | None) -> float:
    if cupon is None:
        return total
    else:
        return total * 0.9


productos = [120, 80.5, 45]
total = calcular_total(productos, 0.16)
print("Total con IVA:", round(total, 2))
print("Con cupón:", round(descuento(total, "AHORRA10"), 2))
