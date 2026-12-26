# Multiprocessing: usar todos los núcleos
import os
import time
from concurrent.futures import ProcessPoolExecutor

TRAMOS = [(i, i + 125_000) for i in range(0, 1_000_000, 125_000)]


def es_primo(n: int) -> bool:
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def contar_primos(tramo: tuple[int, int]) -> int:
    inicio, fin = tramo
    return sum(1 for n in range(inicio, fin) if es_primo(n))


def main() -> None:
    print(f"Núcleos: {os.cpu_count()}")
    inicio = time.perf_counter()
    total = sum(map(contar_primos, TRAMOS))
    segundos = time.perf_counter() - inicio
    print(f"Uno por uno: {total} primos en {segundos:.1f} s")

    inicio = time.perf_counter()
    with ProcessPoolExecutor() as ejecutor:
        total = sum(ejecutor.map(contar_primos, TRAMOS))
    segundos = time.perf_counter() - inicio
    print(f"Con procesos: {total} primos en {segundos:.1f} s")


if __name__ == "__main__":
    main()
