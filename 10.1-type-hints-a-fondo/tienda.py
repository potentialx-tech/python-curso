# Tienda: Optional, genéricos y Protocol
from dataclasses import dataclass
from typing import Protocol


def precio_de(precios: dict[str, float], nombre: str) -> float | None:
    return precios.get(nombre)


precios = {"pan": 25.0, "leche": 30.0}
precio = precio_de(precios, "café")
if precio is None:
    print("No tenemos café.")
else:
    print(f"Con descuento: {precio * 0.9}")


def primero[T](elementos: list[T]) -> T:
    return elementos[0]


print(primero(["pan", "leche"]).upper())


class Describible(Protocol):
    def describir(self) -> str: ...


@dataclass
class Producto:
    nombre: str
    precio: float

    def describir(self) -> str:
        return f"{self.nombre}: ${self.precio}"


@dataclass
class Cliente:
    nombre: str

    def describir(self) -> str:
        return f"Cliente: {self.nombre}"


def mostrar(cosas: list[Describible]) -> None:
    for cosa in cosas:
        print(cosa.describir())


mostrar([Producto("pan", 25.0), Cliente("Ana")])
