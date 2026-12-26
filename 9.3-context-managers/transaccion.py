# Un context manager hecho con una clase
class Transaccion:
    def __init__(self, saldos):
        self.saldos = saldos

    def __enter__(self):
        self.copia = dict(self.saldos)
        return self.saldos

    def __exit__(self, tipo, error, rastro):
        if error is not None:
            self.saldos.clear()
            self.saldos.update(self.copia)
            print(f"Se deshizo todo: {error}")
        return True


saldos = {"ana": 500, "luis": 100}

with Transaccion(saldos) as s:
    s["ana"] -= 300
    s["luis"] += 300
print(saldos)

with Transaccion(saldos) as s:
    s["ana"] -= 900
    s["luis"] += 900
    if s["ana"] < 0:
        raise ValueError("saldo insuficiente")
print(saldos)
