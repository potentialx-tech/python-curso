# Constancias en Word con python-docx
from docx import Document

FECHA = "23 de noviembre de 2026"
asistentes = ["Ana Torres", "Bruno Díaz", "Carla Ruiz"]

for nombre in asistentes:
    documento = Document()
    documento.add_heading("Constancia de participación", level=0)
    parrafo = documento.add_paragraph("Se hace constar que ")
    parrafo.add_run(nombre).bold = True
    parrafo.add_run(" participó en el taller de automatización con Python.")
    documento.add_paragraph(f"Fecha: {FECHA}")
    archivo = f"constancia-{nombre.lower().replace(' ', '-')}.docx"
    documento.save(archivo)
    print("Creada:", archivo)
