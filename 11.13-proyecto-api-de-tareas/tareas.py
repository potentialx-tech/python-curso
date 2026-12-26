# API de tareas con FastAPI y SQLite
import sqlite3
from contextlib import contextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

BASE_DE_DATOS = "tareas.db"
SQL_TABLA = """
    CREATE TABLE IF NOT EXISTS tareas (
        id INTEGER PRIMARY KEY,
        titulo TEXT NOT NULL,
        hecha INTEGER NOT NULL DEFAULT 0
    )
"""
app = FastAPI()


class TareaNueva(BaseModel):
    titulo: str


@contextmanager
def base_de_datos():
    conexion = sqlite3.connect(BASE_DE_DATOS)
    conexion.row_factory = sqlite3.Row
    try:
        with conexion:
            conexion.execute(SQL_TABLA)
            yield conexion
    finally:
        conexion.close()


def como_dict(fila):
    hecha = bool(fila["hecha"])
    return {"id": fila["id"], "titulo": fila["titulo"], "hecha": hecha}


@app.get("/tareas")
def lista():
    with base_de_datos() as bd:
        filas = bd.execute("SELECT * FROM tareas ORDER BY id").fetchall()
    return [como_dict(fila) for fila in filas]


@app.post("/tareas", status_code=201)
def crea(tarea: TareaNueva):
    with base_de_datos() as bd:
        sql = "INSERT INTO tareas (titulo) VALUES (?)"
        cursor = bd.execute(sql, (tarea.titulo,))
    return {"id": cursor.lastrowid, "titulo": tarea.titulo, "hecha": False}


@app.put("/tareas/{id_tarea}/hecha")
def marca_hecha(id_tarea: int):
    with base_de_datos() as bd:
        sql = "UPDATE tareas SET hecha = 1 WHERE id = ?"
        cursor = bd.execute(sql, (id_tarea,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return {"id": id_tarea, "hecha": True}
