# Alcance de variables
SABOR = "con leche"


def preparar_cafe():
    tazas = 2
    print(f"Preparando {tazas} tazas de café {SABOR}.")


preparar_cafe()

puntos = 0


def ganar(actuales, premio):
    return actuales + premio


puntos = ganar(puntos, 10)
puntos = ganar(puntos, 5)
print("Puntos:", puntos)
