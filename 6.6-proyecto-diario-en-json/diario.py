# Diario personal guardado en JSON
import json

ARCHIVO = "diario.json"


def cargar():
    try:
        with open(ARCHIVO, encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []


def guardar(entradas):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(entradas, archivo, indent=2, ensure_ascii=False)


def mostrar(numero, entrada):
    print(f"{numero}. [{entrada['fecha']}] {entrada['texto']}")


def buscar(entradas, palabra):
    encontradas = 0
    for i in range(len(entradas)):
        if palabra.lower() in entradas[i]["texto"].lower():
            mostrar(i + 1, entradas[i])
            encontradas += 1
    if encontradas == 0:
        print("No encontré nada.")


def editar(entradas):
    try:
        numero = int(input("Número de entrada: "))
    except ValueError:
        print("Escribe un número.")
        return
    if not 1 <= numero <= len(entradas):
        print("Ese número no existe.")
        return
    entradas[numero - 1]["texto"] = input("Nuevo texto: ")
    guardar(entradas)
    print("Entrada editada.")


entradas = cargar()
while True:
    opcion = input("1) Escribir 2) Ver 3) Buscar 4) Editar 5) Salir: ")
    if opcion == "1":
        fecha = input("Fecha: ")
        texto = input("¿Qué pasó hoy?: ")
        entradas.append({"fecha": fecha, "texto": texto})
        guardar(entradas)
    elif opcion == "2":
        for i in range(len(entradas)):
            mostrar(i + 1, entradas[i])
    elif opcion == "3":
        buscar(entradas, input("Buscar: "))
    elif opcion == "4":
        editar(entradas)
    elif opcion == "5":
        break
