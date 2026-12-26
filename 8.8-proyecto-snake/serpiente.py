import random
import time
import turtle


class Serpiente:
    def __init__(self):
        self.segmentos = []
        for i in range(3):
            self.crecer((-20 * i, 0))
        self.cabeza = self.segmentos[0]

    def crecer(self, posicion):
        segmento = turtle.Turtle("square")
        segmento.color("lime")
        segmento.penup()
        segmento.goto(posicion)
        self.segmentos.append(segmento)

    def mover(self):
        for i in range(len(self.segmentos) - 1, 0, -1):
            anterior = self.segmentos[i - 1]
            self.segmentos[i].goto(anterior.position())
        self.cabeza.forward(20)

    def girar(self, rumbo):
        if abs(self.cabeza.heading() - rumbo) != 180:
            self.cabeza.setheading(rumbo)

    def choco_consigo(self):
        for segmento in self.segmentos[1:]:
            if self.cabeza.distance(segmento) < 10:
                return True
        return False


class Comida(turtle.Turtle):
    def __init__(self):
        super().__init__("circle")
        self.color("red")
        self.penup()
        self.mover()

    def mover(self):
        x = random.randint(-13, 13) * 20
        y = random.randint(-13, 13) * 20
        self.goto(x, y)


class Marcador(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.puntos = 0
        self.hideturtle()
        self.color("white")
        self.penup()
        self.goto(0, 260)
        self.mostrar()

    def mostrar(self):
        self.clear()
        texto = f"Puntos: {self.puntos}"
        self.write(texto, align="center", font=("Arial", 20))

    def sumar(self):
        self.puntos += 1
        self.mostrar()


pantalla = turtle.Screen()
pantalla.setup(600, 600)
pantalla.bgcolor("black")
pantalla.title("Serpiente")
pantalla.tracer(0)
serpiente = Serpiente()
comida = Comida()
marcador = Marcador()
pantalla.listen()
pantalla.onkey(lambda: serpiente.girar(90), "Up")
pantalla.onkey(lambda: serpiente.girar(270), "Down")
pantalla.onkey(lambda: serpiente.girar(180), "Left")
pantalla.onkey(lambda: serpiente.girar(0), "Right")
jugando = True
while jugando:
    pantalla.update()
    time.sleep(0.1)
    serpiente.mover()

    if serpiente.cabeza.distance(comida) < 15:
        comida.mover()
        serpiente.crecer(serpiente.segmentos[-1].position())
        marcador.sumar()

    x, y = serpiente.cabeza.position()
    if abs(x) > 290 or abs(y) > 290 or serpiente.choco_consigo():
        jugando = False

marcador.goto(0, 0)
marcador.write("Fin del juego", align="center", font=("Arial", 24))
print(f"Fin del juego. Puntos: {marcador.puntos}")
pantalla.exitonclick()
