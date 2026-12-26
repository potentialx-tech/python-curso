# Cada nombre es una etiqueta pegada a un valor
edad = 30
precio = 19.99
nombre = "Ana"
es_estudiante = True

print(type(edad))
print(type(precio))
print(type(nombre))
print(type(es_estudiante))

# Reasignar: la etiqueta se mueve a otro valor
edad = 31
print(edad)

# La misma etiqueta puede apuntar a otro tipo
edad = "treinta y uno"
print(edad, type(edad))
