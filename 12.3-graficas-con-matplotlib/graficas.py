import pandas as pd
import matplotlib.pyplot as plt

gastos = pd.read_csv("gastos.csv")
por_categoria = gastos.groupby("categoria")["monto"].sum()

por_categoria = por_categoria.sort_values()
colores = ["#b0b0b0"] * len(por_categoria)
colores[-1] = "#e4572e"

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(por_categoria.index, por_categoria.values, color=colores)
ax.set_title("La comida es mi gasto más grande del mes")
ax.set_xlabel("Total del mes")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("gastos_por_categoria.png", dpi=150)
print("Guardé gastos_por_categoria.png")

# Cómo creció el gasto en el mes
gastos["fecha"] = pd.to_datetime(gastos["fecha"])
gastos["acumulado"] = gastos["monto"].cumsum()
fig2, ax2 = plt.subplots(figsize=(8, 4.5))
ax2.plot(gastos["fecha"], gastos["acumulado"], marker="o")
ax2.axvline(pd.Timestamp("2026-10-15"), color="gray", linestyle="--")
ax2.set_title("Dos tercios del gasto, en la primera quincena")
ax2.set_ylabel("Gasto acumulado")
ax2.spines[["top", "right"]].set_visible(False)
fig2.autofmt_xdate()
fig2.tight_layout()
fig2.savefig("gasto_acumulado.png", dpi=150)
print("Guardé gasto_acumulado.png")
plt.show()
