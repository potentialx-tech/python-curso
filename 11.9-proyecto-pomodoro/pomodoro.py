# Pomodoro: 25 minutos de trabajo y 5 de descanso
import tkinter as tk
from tkinter import ttk

TRABAJO = 25 * 60
DESCANSO = 5 * 60
MEDIANA = ("Helvetica", 18)
GRANDE = ("Helvetica", 48)


class Pomodoro:
    def __init__(self, ventana):
        self.ventana = ventana
        self.restante = TRABAJO
        self.en_trabajo = True
        self.corriendo = False
        self.ciclos = 0
        ventana.title("Pomodoro")

        self.estado = ttk.Label(ventana, text="Trabajo", font=MEDIANA)
        self.estado.grid(row=0, column=0, columnspan=3, pady=10)
        self.reloj = ttk.Label(ventana, font=GRANDE)
        self.reloj.grid(row=1, column=0, columnspan=3, padx=30)
        botones = [("Iniciar", self.iniciar), ("Pausar", self.pausar),
                   ("Reiniciar", self.reiniciar)]
        for columna, (texto, funcion) in enumerate(botones):
            boton = ttk.Button(ventana, text=texto, command=funcion)
            boton.grid(row=2, column=columna, padx=5, pady=15)
        self.muestra()

    def muestra(self):
        minutos, segundos = divmod(self.restante, 60)
        self.reloj.config(text=f"{minutos:02d}:{segundos:02d}")

    def iniciar(self):
        if not self.corriendo:
            self.corriendo = True
            self.pendiente = self.ventana.after(1000, self.avanza)

    def pausar(self):
        if self.corriendo:
            self.ventana.after_cancel(self.pendiente)
            self.corriendo = False

    def reiniciar(self):
        self.pausar()
        self.en_trabajo = True
        self.restante = TRABAJO
        self.estado.config(text="Trabajo")
        self.muestra()

    def avanza(self):
        if self.restante == 0:
            self.cambia_fase()
        else:
            self.restante -= 1
        self.muestra()
        self.pendiente = self.ventana.after(1000, self.avanza)

    def cambia_fase(self):
        self.ventana.bell()
        if self.en_trabajo:
            self.ciclos += 1
            self.restante = DESCANSO
            self.estado.config(text=f"Descanso · {self.ciclos} hechos")
        else:
            self.restante = TRABAJO
            self.estado.config(text="Trabajo")
        self.en_trabajo = not self.en_trabajo


ventana = tk.Tk()
Pomodoro(ventana)
ventana.mainloop()
