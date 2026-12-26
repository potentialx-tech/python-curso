# Clima de varias ciudades desde una API
import requests

URL = "http://localhost:8000/clima"


def consulta_clima(ciudad):
    parametros = {"ciudad": ciudad}
    try:
        respuesta = requests.get(URL, params=parametros, timeout=5)
    except requests.RequestException:
        print(f"{ciudad}: no hubo respuesta del servidor")
        return None
    if respuesta.status_code != 200:
        print(f"{ciudad}: error {respuesta.status_code}")
        return None
    return respuesta.json()


for ciudad in ["Monterrey", "Bogotá", "Atlantis"]:
    datos = consulta_clima(ciudad)
    if datos is not None:
        print(f"{ciudad}: {datos['temperatura']} °C, {datos['cielo']}")
