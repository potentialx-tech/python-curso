nombre = "Python"

# Índices: la posición de cada carácter
print(nombre[0])
print(nombre[-1])

# Slicing: un pedazo del texto
print(nombre[0:2])
print(nombre[2:])
print(len(nombre))

# Los métodos regresan un texto nuevo
correo = "  Ana.Lopez@Correo.COM  "
correo = correo.strip().lower()
print(correo)
print(correo.upper())
print(correo.replace("ana.lopez", "luis.mora"))

# f-strings: variables dentro del texto
print(f"{nombre} tiene {len(nombre)} letras")
precio = 349.5
print(f"Total: {precio:.2f}")
