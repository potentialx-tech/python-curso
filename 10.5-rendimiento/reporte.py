# Medir antes de optimizar: cProfile
import cProfile
import pstats
import random


def generar_correos(n: int) -> list[str]:
    random.seed(10)
    numeros = [random.randint(1, n) for _ in range(n)]
    return [f" Cliente{x}@Mail.COM" for x in numeros]


def normalizar(correos: list[str]) -> list[str]:
    return [c.strip().lower() for c in correos]


def quitar_repetidos(correos: list[str]) -> list[str]:
    unicos: list[str] = []
    vistos: set[str] = set()
    for c in correos:
        if c not in vistos:
            vistos.add(c)
            unicos.append(c)
    return unicos


def main() -> None:
    correos = normalizar(generar_correos(10_000))
    unicos = quitar_repetidos(correos)
    print(f"Correos únicos: {len(unicos)}")


with cProfile.Profile() as perfil:
    main()
pstats.Stats(perfil).sort_stats("tottime").print_stats("reporte.py")
