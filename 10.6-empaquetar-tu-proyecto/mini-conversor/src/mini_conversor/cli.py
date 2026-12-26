"""Comando convierte: kilómetros a millas."""
import sys

from mini_conversor import km_a_millas


def main() -> None:
    km = float(sys.argv[1])
    print(f"{km} km = {km_a_millas(km)} millas")
