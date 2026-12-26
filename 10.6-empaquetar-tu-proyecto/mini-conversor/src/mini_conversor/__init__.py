"""Conversiones sencillas de unidades."""


def km_a_millas(km: float) -> float:
    return round(km * 0.621371, 2)


def celsius_a_fahrenheit(grados: float) -> float:
    return round(grados * 9 / 5 + 32, 1)
