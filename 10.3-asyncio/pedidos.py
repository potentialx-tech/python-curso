# asyncio: muchas esperas con un solo hilo
import asyncio
import time

PEDIDOS = {"café": 2, "té": 1, "chocolate": 3}


async def preparar(bebida: str, segundos: int) -> str:
    print(f"Empieza: {bebida}")
    await asyncio.sleep(segundos)
    print(f"Lista: {bebida}")
    return bebida


async def main() -> None:
    inicio = time.perf_counter()
    tareas = [preparar(bebida, seg) for bebida, seg in PEDIDOS.items()]
    listas = await asyncio.gather(*tareas)
    print(listas)
    print(f"Tiempo: {time.perf_counter() - inicio:.1f} s")


asyncio.run(main())
