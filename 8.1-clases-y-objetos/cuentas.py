# Ya usas objetos sin saberlo
nombre = "Ana"
print(type(nombre))
print(nombre.upper())


class Cuenta:
    pass


cuenta_ana = Cuenta()
cuenta_ana.titular = "Ana"
cuenta_ana.saldo = 100

cuenta_luis = Cuenta()
cuenta_luis.titular = "Luis"
cuenta_luis.saldo = 50

cuenta_ana.saldo = cuenta_ana.saldo + 30
print(cuenta_ana.titular, cuenta_ana.saldo)
print(cuenta_luis.titular, cuenta_luis.saldo)
print(type(cuenta_ana))
print(cuenta_ana is cuenta_luis)
