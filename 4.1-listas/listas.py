# la lista del súper
compras = ["leche", "pan", "huevos"]
print(compras)
print(compras[0])
print(compras[-1])
print(len(compras))

# cambiar y agregar
compras[1] = "pan integral"
compras.append("café")
compras.insert(0, "tortillas")
print(compras)

# quitar
compras.remove("huevos")
ultimo = compras.pop()
print(f"Quité {ultimo}.")
print(compras)

# ordenar y recorrer
compras.sort()
for producto in compras:
    print(f"- {producto}")

if "leche" in compras:
    print("No olvides la leche.")
