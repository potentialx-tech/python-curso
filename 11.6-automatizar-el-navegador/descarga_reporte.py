# Entrar a un portal y descargar un reporte, sin tocar el ratón
import os

from playwright.sync_api import sync_playwright

PORTAL = "http://localhost:8000/"
USUARIO = os.environ.get("PORTAL_USUARIO", "demo")
CLAVE = os.environ.get("PORTAL_CLAVE", "demo123")
MES = "octubre"

with sync_playwright() as p:
    navegador = p.chromium.launch(headless=True)
    pagina = navegador.new_page()
    pagina.set_default_timeout(5000)
    pagina.goto(PORTAL)
    print("Título:", pagina.title())

    pagina.get_by_label("Usuario").fill(USUARIO)
    pagina.get_by_label("Contraseña").fill(CLAVE)
    pagina.get_by_role("button", name="Entrar").click()
    pagina.wait_for_url("**/reportes.html")
    print("Dentro:", pagina.get_by_role("heading").inner_text())

    pagina.get_by_label("Mes").select_option(MES)
    with pagina.expect_download() as espera:
        pagina.get_by_role("button", name="Descargar reporte").click()
    destino = f"reporte-{MES}.csv"
    espera.value.save_as(destino)
    with open(destino, encoding="utf-8") as archivo:
        renglones = archivo.readlines()
    print("Descargado:", destino, "con", len(renglones), "renglones")
    navegador.close()
