from collections import Counter, defaultdict

VENTAS = [
    ("2026-11-02", "café", 3),
    ("2026-11-02", "pan", 5),
    ("2026-11-03", "café", 2),
    ("2026-11-03", "té", 1),
    ("2026-11-04", "pan", 4),
    ("2026-11-04", "café", 6),
]


def por_dia(ventas):
    """Suma las piezas vendidas por fecha."""
    dias = defaultdict(int)
    for fecha, _, cantidad in ventas:
        dias[fecha] += cantidad
    return dict(dias)


def mas_vendidos(ventas, n=2):
    """Regresa los n productos con más piezas vendidas."""
    conteo = Counter()
    for _, producto, cantidad in ventas:
        conteo[producto] += cantidad
    return conteo.most_common(n)


def registrar(venta, historial=None):
    """Agrega la venta al historial; sin historial, empieza uno nuevo."""
    if historial is None:
        historial = []
    historial.append(venta)
    return historial


if __name__ == "__main__":
    print(por_dia(VENTAS))
    print(mas_vendidos(VENTAS))

    caja_manana = registrar(("2026-11-05", "café", 2))
    caja_tarde = registrar(("2026-11-05", "pan", 1))
    print("Mañana:", caja_manana)
    print("Tarde:", caja_tarde)
