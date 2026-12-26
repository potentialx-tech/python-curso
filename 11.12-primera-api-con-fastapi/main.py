# Mi primera API con FastAPI
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

LIBROS = [
    {"id": 1, "titulo": "Rayuela", "anio": 1963},
    {"id": 2, "titulo": "Ficciones", "anio": 1944},
    {"id": 3, "titulo": "Pedro Páramo", "anio": 1955},
]


class LibroNuevo(BaseModel):
    titulo: str
    anio: int


@app.get("/")
def inicio():
    return {"mensaje": "Hola desde FastAPI"}


@app.get("/libros")
def lista_libros(desde: int | None = None):
    if desde is None:
        return LIBROS
    return [libro for libro in LIBROS if libro["anio"] >= desde]


@app.get("/libros/{id_libro}")
def un_libro(id_libro: int):
    for libro in LIBROS:
        if libro["id"] == id_libro:
            return libro
    raise HTTPException(status_code=404, detail="Libro no encontrado")


@app.post("/libros", status_code=201)
def agrega_libro(libro: LibroNuevo):
    nuevo = {"id": len(LIBROS) + 1, **libro.model_dump()}
    LIBROS.append(nuevo)
    return nuevo
