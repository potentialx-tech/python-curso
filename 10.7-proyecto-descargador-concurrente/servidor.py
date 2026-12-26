# Servidor de práctica: páginas lentas en http://localhost:8000
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class PaginaLenta(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        time.sleep(0.5)  # como un sitio lento
        cuerpo = f"<h1>Página {self.path}</h1>".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, *args) -> None:
        pass  # sin mensajes en la terminal


print("Sirviendo en http://localhost:8000 (Ctrl+C para salir)")
ThreadingHTTPServer(("localhost", 8000), PaginaLenta).serve_forever()
