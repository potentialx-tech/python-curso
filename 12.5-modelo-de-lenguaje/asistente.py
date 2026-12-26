# Con la API real: from anthropic import Anthropic
from ia_simulada import Anthropic

cliente = Anthropic()
MODELO = "claude-haiku-5-5"
INSTRUCCIONES = "Eres un tutor de Python. Contesta en frases cortas."


def preguntar(mensajes):
    respuesta = cliente.messages.create(
        model=MODELO,
        max_tokens=1000,
        system=INSTRUCCIONES,
        messages=mensajes,
    )
    for bloque in respuesta.content:
        if bloque.type == "text":
            return bloque.text


historial = []
while True:
    pregunta = input("Tú: ")
    if pregunta == "salir":
        break
    mensaje = {"role": "user", "content": pregunta}
    historial.append(mensaje)
    texto = preguntar(historial)
    historial.append({"role": "assistant", "content": texto})
    print("Tutor:", texto)
