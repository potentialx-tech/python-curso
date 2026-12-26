# Reporte de calificaciones con openpyxl
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

libro = load_workbook("calificaciones.xlsx")
hoja = libro["Grupo A"]
hoja["E1"] = "Promedio"
hoja["F1"] = "Estado"
conteo = {"Aprobado": 0, "Reprobado": 0, "Incompleto": 0}
rojo = PatternFill(fill_type="solid", start_color="F8D7DA")

for fila in hoja.iter_rows(min_row=2):
    notas = [celda.value for celda in fila[1:4]]
    if None in notas:
        estado = "Incompleto"
    else:
        promedio = sum(notas) / len(notas)
        fila[4].value = promedio
        fila[4].number_format = "0.0"
        if promedio >= 7:
            estado = "Aprobado"
        else:
            estado = "Reprobado"
            for celda in fila:
                celda.fill = rojo
    fila[5].value = estado
    conteo[estado] += 1

for celda in hoja[1]:
    celda.font = Font(bold=True, color="FFFFFF")
    celda.fill = PatternFill(fill_type="solid", start_color="1F4E78")
hoja.column_dimensions["A"].width = 22
hoja.freeze_panes = "A2"

ultimo = hoja.max_row
hoja.cell(row=ultimo + 2, column=4, value="Promedio del grupo")
hoja.cell(row=ultimo + 2, column=5, value=f"=AVERAGE(E2:E{ultimo})")

libro.save("reporte.xlsx")
print(conteo)
print("Guardado: reporte.xlsx")
