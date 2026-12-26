# API de clima de práctica: corre en tu computadora, sin internet.
# Arráncala en una terminal aparte y déjala corriendo:
#     python3 servidor_practica.py
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

# ciudad: (temperatura, cielo, humedad)
CLIMA = {
    "Monterrey": (31, "soleado", 40),
    "Bogotá": (14, "nublado", 78),
    "Ciudad de México": (22, "despejado", 35),
    "Lima": (19, "nublado", 82),
}
# ciudad: [(día, temperatura, cielo), ...] para los próximos tres días
PRONOSTICO = {
    "Monterrey": [("lunes", 32, "soleado"), ("martes", 30, "nublado"),
                  ("miércoles", 27, "lluvia")],
    "Bogotá": [("lunes", 15, "lluvia"), ("martes", 14, "nublado"),
               ("miércoles", 16, "soleado")],
    "Ciudad de México": [("lunes", 23, "soleado"), ("martes", 21, "lluvia"),
                         ("miércoles", 22, "nublado")],
    "Lima": [("lunes", 19, "nublado"), ("martes", 20, "nublado"),
             ("miércoles", 21, "soleado")],
}


class API(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        ciudad = parse_qs(url.query).get("ciudad", [""])[0]
        if url.path == "/clima" and ciudad in CLIMA:
            temperatura, cielo, humedad = CLIMA[ciudad]
            self.responde(200, {"ciudad": ciudad, "temperatura": temperatura,
                                "cielo": cielo, "humedad": humedad})
        elif url.path == "/pronostico" and ciudad in PRONOSTICO:
            dias = [{"dia": d, "temperatura": t, "cielo": c}
                    for d, t, c in PRONOSTICO[ciudad]]
            self.responde(200, {"ciudad": ciudad, "dias": dias})
        else:
            self.responde(404, {"error": "No encontré esa ciudad o esa ruta"})

    def responde(self, codigo, datos):
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, formato, *args):
        pass  # sin bitácora: la terminal se queda limpia


if __name__ == "__main__":
    print("API de práctica en http://localhost:8000  (Ctrl+C para salir)")
    HTTPServer(("localhost", 8000), API).serve_forever()
