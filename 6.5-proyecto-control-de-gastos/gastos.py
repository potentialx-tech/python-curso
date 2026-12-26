# Control de gastos guardado en un CSV
import csv

ARCHIVO = "gastos.csv"
CAMPOS = ["categoria", "concepto", "monto"]


def cargar_gastos():
    gastos = []
    try:
        with open(ARCHIVO, encoding="utf-8", newline="") as archivo:
            for fila in csv.DictReader(archivo):
                fila["monto"] = float(fila["monto"])
                gastos.append(fila)
    except FileNotFoundError:
        pass
    return gastos


def guardar_gastos(gastos):
    with open(ARCHIVO, "w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(gastos)


def pedir_gasto():
    categoria = input("Categoría: ")
    concepto = input("Concepto: ")
    while True:
        try:
            monto = float(input("Monto: "))
            break
        except ValueError:
            print("Escribe solo el número, por ejemplo 12.50")
    return {"categoria": categoria, "concepto": concepto, "monto": monto}


def resumen(gastos):
    por_categoria = {}
    total = 0
    for gasto in gastos:
        cat = gasto["categoria"]
        por_categoria[cat] = por_categoria.get(cat, 0) + gasto["monto"]
        total += gasto["monto"]
    for cat, suma in por_categoria.items():
        print(f"{cat}: {suma:.2f}")
    print(f"Total: {total:.2f}")


gastos = cargar_gastos()
print(f"Tienes {len(gastos)} gastos guardados.")

while True:
    opcion = input("1) Agregar  2) Resumen  3) Salir: ")
    if opcion == "1":
        gastos.append(pedir_gasto())
        guardar_gastos(gastos)
        print("Gasto agregado.")
    elif opcion == "2":
        resumen(gastos)
    elif opcion == "3":
        break
    else:
        print("Opción no válida.")
