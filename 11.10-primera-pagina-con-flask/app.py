# Mi primera página web con Flask
from flask import Flask, render_template

app = Flask(__name__)

LIBROS = [
    {"titulo": "Rayuela", "autor": "Julio Cortázar"},
    {"titulo": "Pedro Páramo", "autor": "Juan Rulfo"},
    {"titulo": "Ficciones", "autor": "Jorge Luis Borges"},
]


@app.route("/")
def inicio():
    return render_template("inicio.html", libros=LIBROS)


@app.route("/saludo/<nombre>")
def saludo(nombre):
    return render_template("saludo.html", nombre=nombre)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
