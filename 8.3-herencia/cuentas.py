class Cuenta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        if monto > self.saldo:
            print(f"{self.titular}: fondos insuficientes")
        else:
            self.saldo -= monto

    def describir(self):
        return f"Cuenta de {self.titular}: {self.saldo}"


class CuentaAhorro(Cuenta):
    def __init__(self, titular, saldo=0, tasa=5):
        super().__init__(titular, saldo)
        self.tasa = tasa

    def aplicar_interes(self):
        self.saldo += self.saldo * self.tasa // 100

    def describir(self):
        return f"{super().describir()} (ahorro al {self.tasa}%)"


ahorro = CuentaAhorro("Luis", 1000)
ahorro.depositar(200)
ahorro.aplicar_interes()
print(ahorro.describir())

normal = Cuenta("Ana", 500)
print(normal.describir())
print(isinstance(ahorro, Cuenta), isinstance(normal, CuentaAhorro))
