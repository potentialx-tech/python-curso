# Pruebas de la API de tareas
import pytest
from fastapi.testclient import TestClient

import tareas

cliente = TestClient(tareas.app)


@pytest.fixture(autouse=True)
def base_de_prueba(tmp_path, monkeypatch):
    monkeypatch.setattr(tareas, "BASE_DE_DATOS", tmp_path / "prueba.db")


def test_empieza_vacia():
    assert cliente.get("/tareas").json() == []


def test_crea_y_lista():
    respuesta = cliente.post("/tareas", json={"titulo": "Comprar pan"})
    assert respuesta.status_code == 201
    tarea = {"id": 1, "titulo": "Comprar pan", "hecha": False}
    assert cliente.get("/tareas").json() == [tarea]


def test_marca_hecha():
    cliente.post("/tareas", json={"titulo": "Estudiar Python"})
    respuesta = cliente.put("/tareas/1/hecha")
    assert respuesta.json() == {"id": 1, "hecha": True}
    assert cliente.get("/tareas").json()[0]["hecha"] is True


def test_tarea_que_no_existe():
    respuesta = cliente.put("/tareas/99/hecha")
    assert respuesta.status_code == 404


def test_titulo_obligatorio():
    respuesta = cliente.post("/tareas", json={})
    assert respuesta.status_code == 422
