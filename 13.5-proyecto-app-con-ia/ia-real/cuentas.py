"""Divide la cuenta: quién pagó qué y quién le paga a quién."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass


def repartir(centavos: int, personas: list[str]) -> list[int]:
    """Reparte centavos entre personas. Los sobrantes van de uno en uno, desde la primera."""
    if not personas:
        raise ValueError("hace falta al menos una persona")
    if centavos <= 0:
        raise ValueError("el monto debe ser mayor que cero")
    base, sobrante = divmod(centavos, len(personas))
    return [base + (1 if i < sobrante else 0) for i in range(len(personas))]


@dataclass
class Gasto:
    descripcion: str
    pagador: str
    centavos: int
    personas: list[str]

    def __post_init__(self) -> None:
        if not self.personas:
            raise ValueError("un gasto necesita al menos una persona")
        if self.centavos <= 0:
            raise ValueError("el monto de un gasto debe ser mayor que cero")


def calcular_saldos(gastos: Iterable[Gasto | dict]) -> dict[str, int]:
    """Saldo = lo que pagó menos lo que le toca. Positivo: le deben. Negativo: debe.

    Acepta objetos Gasto o diccionarios con las mismas claves (los pruebas usan diccionarios).
    """
    saldos: dict[str, int] = {}
    for g in gastos:
        gasto = g if isinstance(g, Gasto) else Gasto(**g)
        saldos[gasto.pagador] = saldos.get(gasto.pagador, 0) + gasto.centavos
        partes = repartir(gasto.centavos, gasto.personas)
        for persona, parte in zip(gasto.personas, partes):
            saldos[persona] = saldos.get(persona, 0) - parte
    return saldos


def liquidar(saldos: dict[str, int]) -> list[tuple[str, str, int]]:
    """Devuelve (quién paga, a quién, centavos) con el mínimo número de pagos.

    Idea: el mínimo es (personas con saldo distinto de cero) menos (máximo número de
    grupos disjuntos que suman cero). Se calcula con programación dinámica sobre
    subconjuntos, O(2^n * n). Para un grupo de amigos (n pequeño) es instantáneo.
    """
    if sum(saldos.values()) != 0:
        raise ValueError("los saldos deben sumar cero")

    nombres = sorted(p for p, s in saldos.items() if s != 0)
    n = len(nombres)
    if n == 0:
        return []
    valores = [saldos[p] for p in nombres]

    total = 1 << n
    suma = [0] * total
    for mask in range(1, total):
        bit = mask & -mask
        suma[mask] = suma[mask ^ bit] + valores[bit.bit_length() - 1]

    # f[mask]: máximo de grupos de suma cero que se pueden cerrar al añadir personas.
    f = [0] * total
    quitar = [0] * total  # qué persona se quitó para llegar a f[mask] óptimo
    for mask in range(1, total):
        mejor, mejor_i = -1, -1
        for i in range(n):
            if mask >> i & 1 and f[mask ^ (1 << i)] > mejor:
                mejor, mejor_i = f[mask ^ (1 << i)], i
        f[mask] = mejor + (1 if suma[mask] == 0 else 0)
        quitar[mask] = mejor_i

    # Reconstruir la cadena de subconjuntos, de menor a mayor.
    cadena = []
    mask = total - 1
    while mask:
        cadena.append(mask)
        mask ^= 1 << quitar[mask]
    cadena.append(0)
    cadena.reverse()

    # Cada punto de la cadena con suma cero cierra un grupo.
    grupos = []
    ultimo = 0
    for actual in cadena[1:]:
        if suma[actual] == 0:
            grupos.append(actual ^ ultimo)
            ultimo = actual

    # Dentro de cada grupo de suma cero bastan (tamaño - 1) pagos.
    pagos: list[tuple[str, str, int]] = []
    for grupo in grupos:
        miembros = [i for i in range(n) if grupo >> i & 1]
        acreedores = sorted(
            ([nombres[i], valores[i]] for i in miembros if valores[i] > 0),
            key=lambda x: (-x[1], x[0]),
        )
        deudores = sorted(
            ([nombres[i], -valores[i]] for i in miembros if valores[i] < 0),
            key=lambda x: (-x[1], x[0]),
        )
        a = d = 0
        while a < len(acreedores) and d < len(deudores):
            monto = min(acreedores[a][1], deudores[d][1])
            pagos.append((deudores[d][0], acreedores[a][0], monto))
            acreedores[a][1] -= monto
            deudores[d][1] -= monto
            if acreedores[a][1] == 0:
                a += 1
            if deudores[d][1] == 0:
                d += 1
    return pagos


def formato(centavos: int) -> str:
    """1234 -> '$12.34', -5334 -> '-$53.34'."""
    signo = "-" if centavos < 0 else ""
    cantidad = abs(centavos)
    return f"{signo}${cantidad // 100}.{cantidad % 100:02d}"


if __name__ == "__main__":
    gastos = [
        Gasto("cena", "Ana", 3000, ["Ana", "Beto", "Carla", "Dani"]),
        Gasto("taxi", "Beto", 1001, ["Beto", "Carla", "Dani"]),
        Gasto("bebidas", "Carla", 2000, ["Ana", "Beto", "Carla", "Dani"]),
        Gasto("postre", "Dani", 500, ["Ana", "Carla"]),
    ]

    saldos = calcular_saldos(gastos)
    print("Saldos:")
    for persona, saldo in sorted(saldos.items()):
        print(f"  {persona:<6} {formato(saldo)}")

    print("Pagos:")
    for quien, a_quien, centavos in liquidar(saldos):
        print(f"  {quien} le paga a {a_quien}: {formato(centavos)}")
