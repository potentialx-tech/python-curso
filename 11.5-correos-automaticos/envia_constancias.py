# Enviar las constancias por correo, con plantilla y archivo adjunto
import mimetypes
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path
from string import Template

SERVIDOR = os.environ.get("SMTP_SERVIDOR", "localhost")
PUERTO = int(os.environ.get("SMTP_PUERTO", "1025"))
USUARIO = os.environ.get("SMTP_USUARIO")
CLAVE = os.environ.get("SMTP_CLAVE")
REMITENTE = "talleres@ejemplo.com"
TALLER = "Automatización con Python"

PLANTILLA = Template("""Hola, $nombre:

Gracias por participar en el taller «$taller».
Te mando tu constancia en el archivo adjunto.

Saludos.""")

asistentes = [
    ("Ana Torres", "ana@ejemplo.com"),
    ("Bruno Díaz", "bruno@ejemplo.com"),
    ("Carla Ruiz", "carla@ejemplo.com"),
]


def crea_correo(nombre, correo):
    mensaje = EmailMessage()
    mensaje["From"] = REMITENTE
    mensaje["To"] = correo
    mensaje["Subject"] = "Tu constancia del taller"
    cuerpo = PLANTILLA.substitute(nombre=nombre, taller=TALLER)
    mensaje.set_content(cuerpo)
    nombre_archivo = f"constancia-{nombre.lower().replace(' ', '-')}.docx"
    archivo = Path("constancias") / nombre_archivo
    tipo, _ = mimetypes.guess_type(archivo)
    principal, secundario = tipo.split("/")
    mensaje.add_attachment(archivo.read_bytes(), maintype=principal,
                           subtype=secundario, filename=archivo.name)
    return mensaje


with smtplib.SMTP(SERVIDOR, PUERTO, timeout=10) as servidor:
    if USUARIO:
        servidor.starttls()
        servidor.login(USUARIO, CLAVE)
    for nombre, correo in asistentes:
        servidor.send_message(crea_correo(nombre, correo))
        print("Enviado a", correo)
