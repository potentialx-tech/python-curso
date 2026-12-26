# El GIL: threads con trabajo de CPU
import time
from concurrent.futures import ThreadPoolExecutor


def contar(n: int) -> int:
    total = 0
    for i in range(n):
        total += i
    return total


N = 10_000_000
inicio = time.perf_counter()
for _ in range(4):
    contar(N)
print(f"Uno por uno: {time.perf_counter() - inicio:.1f} s")

inicio = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as ejecutor:
    ejecutor.map(contar, [N] * 4)
print(f"Con 4 threads: {time.perf_counter() - inicio:.1f} s")
