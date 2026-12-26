import math
import os
import random
from datetime import date
from pathlib import Path

alumnos = ["Ana", "Luis", "Marta", "Pedro", "Sofía", "Diego", "Lucía"]

# datetime: cuántos días faltan para el torneo
hoy = date.today()
torneo = date(2026, 12, 12)
faltan = (torneo - hoy).days
print(f"Hoy es {hoy}. Faltan {faltan} días para el torneo.")

# math: cuántos equipos de tres salen
equipos = math.ceil(len(alumnos) / 3)
print(f"Equipos de tres: {equipos}")

# random: revolver la lista y sortear un capitán
random.shuffle(alumnos)
capitan = random.choice(alumnos)
print("Orden:", ", ".join(alumnos))
print("Capitán:", capitan)

# pathlib: guardar el sorteo en un archivo
carpeta = Path("sorteos")
carpeta.mkdir(exist_ok=True)
archivo = carpeta / f"sorteo-{hoy}.txt"
archivo.write_text(", ".join(alumnos), encoding="utf-8")
print("Guardado en", archivo)

# os: qué hay ahora en la carpeta
print(os.listdir(carpeta))
