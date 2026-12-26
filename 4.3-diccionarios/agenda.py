# agenda: a cada nombre le toca un teléfono
agenda = {"Ana": "555-1234", "Luis": "555-9876"}
print(agenda)
print(agenda["Ana"])

# agregar, cambiar y borrar
agenda["Marta"] = "555-4567"
agenda["Luis"] = "555-0000"
del agenda["Ana"]
print(agenda)

# recorrer: cada vuelta trae una clave y su valor
for nombre, telefono in agenda.items():
    print(f"{nombre}: {telefono}")

# buscar sin que truene
buscado = input("¿A quién buscas? ").strip()
print(agenda.get(buscado, "No está en la agenda."))
