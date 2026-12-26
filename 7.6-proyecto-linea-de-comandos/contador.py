"""Cuenta las palabras de un archivo de texto."""

import argparse
from pathlib import Path


def leer_palabras(ruta: Path) -> list[str]:
    texto = ruta.read_text(encoding="utf-8").lower()
    palabras = []
    for palabra in texto.split():
        limpia = palabra.strip(".,;:¡!¿?")
        if limpia:
            palabras.append(limpia)
    return palabras


def contar(palabras: list[str]) -> dict[str, int]:
    conteo: dict[str, int] = {}
    for palabra in palabras:
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def ranking(conteo: dict[str, int], n: int) -> list[tuple[str, int]]:
    ordenadas = sorted(conteo.items(), key=lambda p: p[1], reverse=True)
    return ordenadas[:n]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", help="el texto que vas a contar")
    parser.add_argument(
        "--top",
        type=int,
        default=5,
        metavar="N",
        help="cuántas palabras mostrar (5 si no dices nada)",
    )
    parser.add_argument(
        "--minimo",
        type=int,
        default=1,
        metavar="N",
        help="ignora las palabras de menos de N letras",
    )
    args = parser.parse_args()

    ruta = Path(args.archivo)
    if not ruta.exists():
        parser.error(f"no encuentro el archivo {ruta}")
    palabras = [p for p in leer_palabras(ruta) if len(p) >= args.minimo]
    conteo = contar(palabras)
    print(f"{len(palabras)} palabras, {len(conteo)} distintas")
    for palabra, veces in ranking(conteo, args.top):
        print(f"{veces:>3}  {palabra}")


if __name__ == "__main__":
    main()
