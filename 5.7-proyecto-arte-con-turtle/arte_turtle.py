# Arte con turtle
import turtle

pantalla = turtle.Screen()
pantalla.setup(800, 600)
pantalla.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.pensize(2)
t.color("white")


def mover(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


def poligono(lados, largo):
    for _ in range(lados):
        t.forward(largo)
        t.left(360 / lados)


def flor(petalos, largo):
    colores = ["tomato", "gold", "turquoise", "orchid"]
    for i in range(petalos):
        t.color(colores[i % len(colores)])
        poligono(4, largo)
        t.left(360 / petalos)


x = -300
for lados, largo in [(3, 80), (4, 80), (6, 50), (36, 8)]:
    mover(x, 150)
    poligono(lados, largo)
    x += 170

mover(0, -130)
flor(36, 100)
t.hideturtle()
print("Dibujo terminado. Cierra la ventana para salir.")

turtle.done()
