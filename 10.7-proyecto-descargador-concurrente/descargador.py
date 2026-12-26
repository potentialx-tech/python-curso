# Proyecto: descargador concurrente con asyncio
import asyncio
import time

import httpx

URLS = [f"http://localhost:8000/pagina/{n}" for n in range(1, 21)]
LIMITE = asyncio.Semaphore(5)


def reporta(nombre: str, total: int, inicio: float) -> None:
    segundos = time.perf_counter() - inicio
    print(f"{nombre}: {len(URLS)} páginas, {total} bytes, {segundos:.1f} s")


def descargar_secuencial() -> int:
    total = 0
    with httpx.Client() as cliente:
        for url in URLS:
            total += len(cliente.get(url).content)
    return total


async def descargar(cliente: httpx.AsyncClient, url: str) -> int:
    async with LIMITE:
        respuesta = await cliente.get(url)
    return len(respuesta.content)


async def descargar_concurrente() -> int:
    async with httpx.AsyncClient() as cliente:
        tareas = [descargar(cliente, url) for url in URLS]
        tamanos = await asyncio.gather(*tareas)
    return sum(tamanos)


inicio = time.perf_counter()
total = descargar_secuencial()
reporta("Uno por uno", total, inicio)

inicio = time.perf_counter()
total = asyncio.run(descargar_concurrente())
reporta("Concurrente", total, inicio)
