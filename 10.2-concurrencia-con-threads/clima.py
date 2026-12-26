# Threads: esperar varias respuestas a la vez
import time
from concurrent.futures import ThreadPoolExecutor

CLIMA = {"Monterrey": 31, "Lima": 19, "Madrid": 24, "Bogotá": 16}


def consultar(ciudad: str) -> str:
    time.sleep(1)  # simula un servidor lento
    return f"{ciudad}: {CLIMA[ciudad]} °C"


inicio = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as ejecutor:
    for respuesta in ejecutor.map(consultar, CLIMA):
        print(respuesta)
print(f"Tiempo: {time.perf_counter() - inicio:.1f} s")
