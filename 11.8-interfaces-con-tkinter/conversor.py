# Conversor de temperatura con Tkinter
import tkinter as tk
from tkinter import ttk


def convierte(evento=None):
    try:
        celsius = float(entrada.get())
    except ValueError:
        resultado.config(text="Escribe un número", foreground="red")
        return
    fahrenheit = celsius * 9 / 5 + 32
    resultado.config(text=f"{fahrenheit:.1f} °F", foreground="black")


ventana = tk.Tk()
ventana.title("Conversor")

etiqueta = ttk.Label(ventana, text="Grados Celsius:")
etiqueta.grid(row=0, column=0, padx=10, pady=10)
entrada = ttk.Entry(ventana, width=10)
entrada.grid(row=0, column=1, padx=10)
boton = ttk.Button(ventana, text="Convertir", command=convierte)
boton.grid(row=1, column=0, columnspan=2)
resultado = ttk.Label(ventana, font=("Helvetica", 16))
resultado.grid(row=2, column=0, columnspan=2, pady=10)

entrada.bind("<Return>", convierte)
entrada.focus()
ventana.mainloop()
