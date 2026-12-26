"""Cliente de IA simulado para el proyecto final: practica sin cuenta y sin gastar.

Imita la forma de la librería anthropic. Para usar el modelo real:
pip install anthropic, guarda tu clave en ANTHROPIC_API_KEY
y cambia el import por: from anthropic import Anthropic
"""
from types import SimpleNamespace


class _Mensajes:
    def create(self, model, max_tokens, messages, system=None):
        # Lee los datos del último mensaje («clave: valor») y redacta con plantilla
        lineas = messages[-1]["content"].splitlines()
        d = dict(x.split(": ", 1) for x in lineas if ": " in x)
        texto = (f"La semana cerró con {int(d['total']):,} de ingreso, "
                 f"{d['cambio']}% más que la anterior. "
                 f"{d['mejor_sucursal']} fue la sucursal más fuerte y "
                 f"{d['producto_estrella'].lower()} el producto que más se vendió. "
                 f"Conviene asegurar inventario de {d['producto_estrella'].lower()} "
                 f"en {d['mejor_sucursal']} para la próxima semana.")
        bloques = [SimpleNamespace(type="thinking", thinking=""),
                   SimpleNamespace(type="text", text=texto)]
        return SimpleNamespace(content=bloques, stop_reason="end_turn")


class Anthropic:
    def __init__(self, api_key=None):
        self.messages = _Mensajes()
