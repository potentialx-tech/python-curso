class Cuenta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto
        print(f"{self.titular} depositó {monto}. Saldo: {self.saldo}")

    def retirar(self, monto):
        if monto > self.saldo:
            print(f"{self.titular}: fondos insuficientes")
        else:
            self.saldo -= monto
            print(f"{self.titular} retiró {monto}. Saldo: {self.saldo}")


cuenta_ana = Cuenta("Ana", 100)
cuenta_luis = Cuenta("Luis")
print(cuenta_ana.titular, cuenta_ana.saldo)
print(cuenta_luis.titular, cuenta_luis.saldo)
cuenta_ana.depositar(30)
cuenta_luis.retirar(20)
cuenta_luis.depositar(50)
cuenta_luis.retirar(20)
