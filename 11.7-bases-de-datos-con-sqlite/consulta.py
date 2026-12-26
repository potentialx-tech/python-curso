# Consultar los libros guardados
import sqlite3

conexion = sqlite3.connect("lecturas.db")


def libros_de(autor):
    consulta = "SELECT titulo FROM libros WHERE autor = ?"
    filas = conexion.execute(consulta, (autor,)).fetchall()
    return [fila[0] for fila in filas]


resumen = "SELECT COUNT(*), AVG(calificacion) FROM libros"
total, promedio = conexion.execute(resumen).fetchone()
print("Libros:", total, "· calificación promedio:", promedio)

consulta = "SELECT titulo, paginas FROM libros ORDER BY paginas"
for titulo, paginas in conexion.execute(consulta):
    print(f"{titulo}: {paginas} páginas")

print(libros_de("Flannery O'Connor"))
conexion.close()
