"""Cliente de IA simulado: practica sin cuenta y sin gastar.

Imita la forma de la librería anthropic. Para usar el modelo real:
pip install anthropic, guarda tu clave en ANTHROPIC_API_KEY
y cambia el import por: from anthropic import Anthropic
"""
from types import SimpleNamespace


class _Mensajes:
    def create(self, model, max_tokens, messages, system=None):
        ultima = messages[-1]["content"].lower()
        todo = " ".join(m["content"].lower() for m in messages)
        if "indexerror" in ultima:
            texto = ("Pasa cuando pides una posición que no existe, "
                     "como lista[5] en una lista de tres.")
        elif "evit" in ultima and "indexerror" in todo:
            texto = ("Revisa que el índice sea menor que len(lista), "
                     "o recorre la lista con un for.")
        elif "evit" in ultima:
            texto = "¿Evitar qué? No sé de qué estamos hablando."
        else:
            texto = "(Respuesta simulada: con la API real, aquí contesto.)"
        bloques = [SimpleNamespace(type="thinking", thinking=""),
                   SimpleNamespace(type="text", text=texto)]
        return SimpleNamespace(content=bloques, stop_reason="end_turn")


class Anthropic:
    def __init__(self, api_key=None):
        self.messages = _Mensajes()
