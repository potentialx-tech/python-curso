# Calculadora de propinas: divide la cuenta entre amigos

# 1. Pedir los datos
cuenta = float(input("Total de la cuenta: "))
porcentaje = int(input("Porcentaje de propina (10, 15, 20): "))
personas = int(input("¿Entre cuántas personas? "))

# 2. Calcular
propina = cuenta * porcentaje / 100
total = cuenta + propina
por_persona = total / personas

# 3. Mostrar el resultado
print(f"Propina: {propina:.2f}")
print(f"Total con propina: {total:.2f}")
print(f"Cada quien paga: {por_persona:.2f}")
