# Guardar libros en una base de datos SQLite
import sqlite3

SQL_TABLA = """
    CREATE TABLE IF NOT EXISTS libros (
        id INTEGER PRIMARY KEY,
        titulo TEXT NOT NULL,
        autor TEXT NOT NULL,
        paginas INTEGER,
        calificacion INTEGER
    )
"""
SQL_AGREGA = """
    INSERT INTO libros (titulo, autor, paginas, calificacion)
    VALUES (?, ?, ?, ?)
"""
libros = [
    ("Rayuela", "Julio Cortázar", 600, 5),
    ("Pedro Páramo", "Juan Rulfo", 124, 5),
    ("Sangre sabia", "Flannery O'Connor", 236, 4),
    ("Ficciones", "Jorge Luis Borges", 174, 4),
]

conexion = sqlite3.connect("lecturas.db")
conexion.execute(SQL_TABLA)
with conexion:
    conexion.executemany(SQL_AGREGA, libros)
print("Guardados:", len(libros))
conexion.close()
