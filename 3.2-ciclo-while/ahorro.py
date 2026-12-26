meta = 100
ahorro = 0

while ahorro < meta:
    deposito = int(input("¿Cuánto guardas hoy? "))
    ahorro += deposito
    print(f"Llevas {ahorro} de {meta}.")

print("¡Llegaste a tu meta!")
