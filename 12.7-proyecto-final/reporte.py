import textwrap

import pandas as pd
import requests

# Con la API real: from anthropic import Anthropic
from ia_simulada import Anthropic

URL = "http://localhost:8000/ventas.json"
INSTRUCCIONES = "Eres analista de una cafetería. Escribe tres frases."
cliente = Anthropic()


def descargar_ventas():
    respuesta = requests.get(URL, timeout=5)
    respuesta.raise_for_status()
    return respuesta.json()


def resumir(datos):
    ventas = pd.DataFrame(datos["ventas"])
    ventas["ingreso"] = ventas["unidades"] * ventas["precio"]
    total = ventas["ingreso"].sum()
    cambio = (total / datos["total_semana_pasada"] - 1) * 100
    por_sucursal = ventas.groupby("sucursal")["ingreso"].sum()
    por_producto = ventas.groupby("producto")["unidades"].sum()
    return {
        "total": total,
        "cambio": round(cambio, 1),
        "mejor_sucursal": por_sucursal.idxmax(),
        "producto_estrella": por_producto.idxmax(),
    }


def redactar(resumen):
    lineas = [f"{clave}: {valor}" for clave, valor in resumen.items()]
    pedido = "Resume la semana:\n" + "\n".join(lineas)
    respuesta = cliente.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        system=INSTRUCCIONES,
        messages=[{"role": "user", "content": pedido}],
    )
    for bloque in respuesta.content:
        if bloque.type == "text":
            return bloque.text


try:
    datos = descargar_ventas()
except requests.ConnectionError:
    print("No pude conectar con la API. ¿Está prendido el servidor?")
else:
    print(f"Descargué {len(datos['ventas'])} ventas.")
    resumen = resumir(datos)
    for clave, valor in resumen.items():
        print(f"  {clave}: {valor}")
    texto = redactar(resumen)
    print(textwrap.fill(texto, 60))
    with open("reporte.txt", "w", encoding="utf-8") as archivo:
        archivo.write(texto + "\n")
    print("Guardé reporte.txt")
