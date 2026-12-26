from contextlib import contextmanager


# El mismo context manager, con un generador
@contextmanager
def transaccion(saldos):
    copia = dict(saldos)
    try:
        yield saldos
    except ValueError as error:
        saldos.clear()
        saldos.update(copia)
        print(f"Se deshizo todo: {error}")


saldos = {"ana": 500, "luis": 100}

with transaccion(saldos) as s:
    s["ana"] -= 900
    s["luis"] += 900
    if s["ana"] < 0:
        raise ValueError("saldo insuficiente")
print(saldos)
