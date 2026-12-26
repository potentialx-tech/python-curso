# Una lista guarda todo, aunque se repita
asistentes = ["Ana", "Luis", "Ana", "Sofía", "Luis", "Ana"]
print(len(asistentes))

# Un set se queda con uno de cada uno
unicos = set(asistentes)
print(len(unicos))
print(sorted(unicos))

unicos.add("Marco")
unicos.add("Ana")
print(len(unicos))
print("Sofía" in unicos)

# Dos talleres: ¿quién está en cuál?
dibujo = {"Ana", "Luis", "Sofía"}
musica = {"Luis", "Marco", "Sofía", "Elena"}

print(sorted(dibujo | musica))
print(sorted(dibujo & musica))
print(sorted(dibujo - musica))
print(sorted(dibujo ^ musica))
