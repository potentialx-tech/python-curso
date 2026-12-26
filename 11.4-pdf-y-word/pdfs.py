# Leer y unir PDFs con pypdf
from pathlib import Path

from pypdf import PdfReader, PdfWriter

union = PdfWriter()
for archivo in sorted(Path("reportes").glob("*.pdf")):
    lector = PdfReader(archivo)
    texto = lector.pages[0].extract_text()
    if texto:
        titulo = texto.splitlines()[0]
    else:
        titulo = "sin texto (¿escaneado?)"
    print(f"{archivo.name}: {len(lector.pages)} pág. · {titulo}")
    union.append(lector)

union.write("reportes-unidos.pdf")
print("Unido: reportes-unidos.pdf con", len(union.pages), "páginas")
