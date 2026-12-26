# Catálogo de una librería con web scraping responsable
import time
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

SITIO = "http://localhost:8000/"
AGENTE = "LectorDelCurso/1.0"
robots = RobotFileParser(SITIO + "robots.txt")
robots.read()


def muestra_libros(pagina):
    for libro in pagina.find_all("article", class_="libro"):
        titulo = libro.find("h2").get_text(strip=True)
        etiqueta = libro.find("p", class_="autor")
        if etiqueta is None:
            autor = "autor desconocido"
        else:
            autor = etiqueta.get_text(strip=True)
        print(f"{titulo} · {autor}")


for nombre in ["index.html", "pagina2.html", "privado/clientes.html"]:
    url = SITIO + nombre
    if not robots.can_fetch(AGENTE, url):
        print("robots.txt no lo permite:", nombre)
        continue

    encabezados = {"User-Agent": AGENTE}
    respuesta = requests.get(url, headers=encabezados, timeout=5)
    pagina = BeautifulSoup(respuesta.content, "html.parser")
    muestra_libros(pagina)
    time.sleep(1)
