# Blog con Flask y SQLite: publicar, listar y editar
import sqlite3

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)
BASE_DE_DATOS = "blog.db"
SQL_NUEVA = "INSERT INTO entradas (titulo, texto) VALUES (?, ?)"
SQL_EDITA = "UPDATE entradas SET titulo = ?, texto = ? WHERE id = ?"


def consulta(sql, parametros=()):
    conexion = sqlite3.connect(BASE_DE_DATOS)
    conexion.row_factory = sqlite3.Row
    with conexion:
        filas = conexion.execute(sql, parametros).fetchall()
    conexion.close()
    return filas


def busca(id_entrada):
    filas = consulta("SELECT * FROM entradas WHERE id = ?", (id_entrada,))
    if not filas:
        abort(404)
    return filas[0]


consulta("""
    CREATE TABLE IF NOT EXISTS entradas (
        id INTEGER PRIMARY KEY,
        titulo TEXT NOT NULL,
        texto TEXT NOT NULL
    )
""")


@app.route("/")
def inicio():
    entradas = consulta("SELECT id, titulo FROM entradas ORDER BY id DESC")
    return render_template("inicio.html", entradas=entradas)


@app.route("/entrada/<int:id_entrada>")
def ver(id_entrada):
    return render_template("entrada.html", entrada=busca(id_entrada))


@app.route("/nueva", methods=["GET", "POST"])
def nueva():
    if request.method == "POST":
        datos = (request.form["titulo"], request.form["texto"])
        consulta(SQL_NUEVA, datos)
        return redirect(url_for("inicio"))
    return render_template("formulario.html", entrada=None)


@app.route("/editar/<int:id_entrada>", methods=["GET", "POST"])
def editar(id_entrada):
    entrada = busca(id_entrada)
    if request.method == "POST":
        datos = (request.form["titulo"], request.form["texto"], id_entrada)
        consulta(SQL_EDITA, datos)
        return redirect(url_for("ver", id_entrada=id_entrada))
    return render_template("formulario.html", entrada=entrada)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
