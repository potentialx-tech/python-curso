# Leer un CSV y guardar un resumen en JSON
import csv
import json

with open("alumnos.csv", encoding="utf-8") as archivo:
    alumnos = list(csv.DictReader(archivo))

total = 0
for alumno in alumnos:
    total += int(alumno["nota"])
promedio = total / len(alumnos)
print(f"Promedio: {promedio:.1f}")

aprobados = [a["nombre"] for a in alumnos if int(a["nota"]) >= 8]
resumen = {"promedio": round(promedio, 1), "aprobados": aprobados}

with open("resumen.json", "w", encoding="utf-8") as archivo:
    json.dump(resumen, archivo, indent=4)
print("Resumen guardado.")

with open("resumen.json", encoding="utf-8") as archivo:
    copia = json.load(archivo)
print(copia["aprobados"])
