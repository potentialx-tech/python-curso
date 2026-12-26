"""Divide la cuenta: quién le paga a quién después de una salida."""

from dataclasses import dataclass


@dataclass
class Gasto:
    descripcion: str
    pago: str
    centavos: int
    entre: list[str]

    def __post_init__(self):
        if self.centavos <= 0:
            raise ValueError(
                f"{self.descripcion}: el monto debe ser mayor que cero"
            )
        if not self.entre:
            raise ValueError(
                f"{self.descripcion}: no hay entre quiénes repartir"
            )


def repartir(centavos: int, personas: int) -> list[int]:
    """Partes casi iguales; los centavos que sobran van de uno en uno."""
    base, sobrante = divmod(centavos, personas)
    return [base + 1 if i < sobrante else base for i in range(personas)]


def calcular_saldos(gastos: list[Gasto]) -> dict[str, int]:
    """Lo que pagó cada quien menos lo que le toca."""
    saldos = {}
    for gasto in gastos:
        saldos[gasto.pago] = saldos.get(gasto.pago, 0) + gasto.centavos
        partes = repartir(gasto.centavos, len(gasto.entre))
        for persona, parte in zip(gasto.entre, partes):
            saldos[persona] = saldos.get(persona, 0) - parte
    return saldos


def liquidar(saldos: dict[str, int]) -> list[tuple[str, str, int]]:
    """Pagos que dejan todo en cero, del que más debe al que más le deben."""
    deudores = sorted(
        ([persona, -saldo] for persona, saldo in saldos.items() if saldo < 0),
        key=lambda par: -par[1],
    )
    acreedores = sorted(
        ([persona, saldo] for persona, saldo in saldos.items() if saldo > 0),
        key=lambda par: -par[1],
    )
    pagos = []
    i = j = 0
    while i < len(deudores) and j < len(acreedores):
        monto = min(deudores[i][1], acreedores[j][1])
        pagos.append((deudores[i][0], acreedores[j][0], monto))
        deudores[i][1] -= monto
        acreedores[j][1] -= monto
        if deudores[i][1] == 0:
            i += 1
        if acreedores[j][1] == 0:
            j += 1
    return pagos


def formato(centavos: int) -> str:
    signo = "-" if centavos < 0 else ""
    centavos = abs(centavos)
    return f"{signo}${centavos // 100}.{centavos % 100:02d}"


if __name__ == "__main__":
    gastos = [
        Gasto("Tacos", "Ana", 48000, ["Ana", "Beto", "Caro", "Dani"]),
        Gasto("Gasolina", "Beto", 30000, ["Ana", "Beto", "Caro", "Dani"]),
        Gasto("Helados", "Caro", 10000, ["Beto", "Caro", "Dani"]),
    ]
    saldos = calcular_saldos(gastos)
    for persona, saldo in saldos.items():
        print(f"{persona}: {formato(saldo)}")
    print()
    for deudor, acreedor, centavos in liquidar(saldos):
        print(f"{deudor} le paga {formato(centavos)} a {acreedor}")
