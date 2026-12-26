# Inventario de una papelería


class SinExistenciasError(Exception):
    pass


inventario = {"cuadernos": 5, "lápices": 12}


def vender(producto, cantidad):
    if cantidad <= 0:
        raise ValueError(f"Cantidad {cantidad}: debe ser mayor que 0.")
    hay = inventario[producto]
    if cantidad > hay:
        raise SinExistenciasError(f"Hay {hay}, pediste {cantidad}.")
    inventario[producto] -= cantidad


pedidos = [("cuadernos", 2), ("lápices", -1), ("cuadernos", 8)]
for producto, cantidad in pedidos:
    try:
        vender(producto, cantidad)
        print(f"Vendiste {cantidad} {producto}.")
    except SinExistenciasError as error:
        print("Sin existencias:", error)
    except ValueError as error:
        print("Pedido no válido:", error)
print(inventario)
