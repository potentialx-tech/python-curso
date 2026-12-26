class Cuenta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self._saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    @property
    def titular(self):
        return self._titular

    @titular.setter
    def titular(self, nuevo):
        if nuevo.strip() == "":
            raise ValueError("El titular no puede quedar vacío")
        self._titular = nuevo

    def retirar(self, monto):
        if monto > self._saldo:
            raise ValueError("Fondos insuficientes")
        self._saldo -= monto


cuenta = Cuenta("Ana", 100)
cuenta.retirar(30)
print(cuenta.saldo)
cuenta.titular = "Ana López"
print(cuenta.titular)
try:
    cuenta.titular = ""
except ValueError as error:
    print("Error:", error)
