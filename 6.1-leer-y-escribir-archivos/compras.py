# Guardar y leer una lista de compras
compras = ["Pan", "Leche", "Café"]

with open("compras.txt", "w", encoding="utf-8") as archivo:
    for producto in compras:
        archivo.write(producto + "\n")
print("Lista guardada.")

with open("compras.txt", "a", encoding="utf-8") as archivo:
    archivo.write("Huevos\n")

with open("compras.txt", encoding="utf-8") as archivo:
    for renglon in archivo:
        print("-", renglon.strip())
