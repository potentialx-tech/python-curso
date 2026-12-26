from tabulate import tabulate

gastos = [
    ["Renta", 8500],
    ["Comida", 3200],
    ["Transporte", 950],
    ["Internet", 600],
]
print(tabulate(gastos, headers=["Concepto", "Monto"]))
