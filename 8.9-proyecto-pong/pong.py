import time
import turtle


class Paleta(turtle.Turtle):
    def __init__(self, x):
        super().__init__("square")
        self.color("white")
        self.shapesize(5, 1)
        self.penup()
        self.goto(x, 0)

    def subir(self):
        if self.ycor() < 240:
            self.sety(self.ycor() + 20)

    def bajar(self):
        if self.ycor() > -240:
            self.sety(self.ycor() - 20)


class Pelota(turtle.Turtle):
    def __init__(self):
        super().__init__("circle")
        self.color("white")
        self.penup()
        self.dx = 3
        self.dy = 2

    def mover(self):
        self.goto(self.xcor() + self.dx, self.ycor() + self.dy)
        if abs(self.ycor()) > 290:
            self.dy = -self.dy

    def toca(self, paleta):
        cerca_x = abs(self.xcor() - paleta.xcor()) < 20
        cerca_y = abs(self.ycor() - paleta.ycor()) < 60
        return cerca_x and cerca_y

    def reiniciar(self):
        self.goto(0, 0)
        self.dx = -self.dx


class Marcador(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.izquierda = 0
        self.derecha = 0
        self.hideturtle()
        self.color("white")
        self.penup()
        self.goto(0, 250)
        self.mostrar()

    def mostrar(self):
        self.clear()
        texto = f"{self.izquierda}    {self.derecha}"
        self.write(texto, align="center", font=("Courier", 32))

    def anotar(self, lado):
        if lado == "izquierda":
            self.izquierda += 1
        else:
            self.derecha += 1
        self.mostrar()

    def hay_ganador(self):
        return self.izquierda == 3 or self.derecha == 3


pantalla = turtle.Screen()
pantalla.setup(800, 600)
pantalla.bgcolor("black")
pantalla.title("Pong")
pantalla.tracer(0)

izquierda = Paleta(-350)
derecha = Paleta(350)
pelota = Pelota()
marcador = Marcador()
pantalla.listen()
pantalla.onkeypress(izquierda.subir, "w")
pantalla.onkeypress(izquierda.bajar, "s")
pantalla.onkeypress(derecha.subir, "Up")
pantalla.onkeypress(derecha.bajar, "Down")

while not marcador.hay_ganador():
    pantalla.update()
    time.sleep(0.01)
    pelota.mover()

    if pelota.dx > 0 and pelota.toca(derecha):
        pelota.dx = -pelota.dx
    if pelota.dx < 0 and pelota.toca(izquierda):
        pelota.dx = -pelota.dx

    if pelota.xcor() > 390:
        marcador.anotar("izquierda")
        pelota.reiniciar()
    if pelota.xcor() < -390:
        marcador.anotar("derecha")
        pelota.reiniciar()

print(f"Final: {marcador.izquierda} a {marcador.derecha}")
pantalla.exitonclick()
