import pandas as pd

gastos = pd.read_csv("gastos.csv")
print(gastos.head())
print(gastos.shape)

total = gastos["monto"].sum()
print("Total del mes:", total)

grandes = gastos[gastos["monto"] > 600]
print(grandes)

es_comida = gastos["categoria"] == "comida"
es_cara = gastos["monto"] > 500
print(gastos[es_comida & es_cara])

por_categoria = gastos.groupby("categoria")["monto"].sum()
por_categoria = por_categoria.sort_values(ascending=False)
print(por_categoria)
print((por_categoria / total * 100).round(1))
por_categoria.to_csv("resumen.csv")
print("Guardé resumen.csv")
