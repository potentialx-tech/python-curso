import re

# Encontrar todos los teléfonos de un texto
texto = "Llama al 55 1234 5678 o al 33-9876-5432 antes del viernes."
telefonos = re.findall(r"\d{2}[ -]\d{4}[ -]\d{4}", texto)
print(telefonos)

# Validar correos: el texto completo tiene que cumplir el patrón
patron = r"[\w.-]+@[\w-]+\.[a-z]{2,}"
correos = [
    "ana@correo.com",
    "sofía.ruiz@empresa.mx",
    "luis@@correo.com",
    "escribe a ana@correo.com",
]
for correo in correos:
    if re.fullmatch(patron, correo):
        print("Válido:", correo)
    else:
        print("Inválido:", correo)

# Sacar las partes de una fecha con grupos
fecha = re.search(r"(\d{2})/(\d{2})/(\d{4})", "Entrega: 15/03/2026")
dia, mes, anio = fecha.groups()
print(dia, mes, anio)
