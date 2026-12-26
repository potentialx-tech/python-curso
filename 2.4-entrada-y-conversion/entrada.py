# input() siempre regresa texto
nombre = input("¿Cómo te llamas? ")
print(f"Hola, {nombre}")

# Números que escribe la persona
manzanas = int(input("¿Cuántas manzanas tienes? "))
compradas = int(input("¿Cuántas compraste hoy? "))
print(f"Ahora tienes {manzanas + compradas} manzanas")

# float() para números con decimales
estatura = float(input("¿Cuánto mides en metros? "))
print(f"En centímetros: {estatura * 100}")
