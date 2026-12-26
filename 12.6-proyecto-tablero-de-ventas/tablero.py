import pandas as pd
import matplotlib.pyplot as plt

ventas = pd.read_csv("ventas.csv")
ventas["ingreso"] = ventas["unidades"] * ventas["precio"]
print(ventas.head(3))

por_mes = ventas.groupby("mes")["ingreso"].sum()
orden = ["ene", "feb", "mar", "abr", "may", "jun"]
por_mes = por_mes.reindex(orden)
print(por_mes)
por_sucursal = ventas.groupby("sucursal")["ingreso"].sum()
por_sucursal = por_sucursal.sort_values()
por_producto = ventas.groupby("producto")["unidades"].sum()
total = ventas["ingreso"].sum()
crecimiento = (por_mes.iloc[-1] / por_mes.iloc[0] - 1) * 100
print(f"Ingreso total: {total:,}")
print(f"Crecimiento de ene a jun: {crecimiento:.1f}%")
print("Mejor sucursal:", por_sucursal.index[-1])

fig, ejes = plt.subplots(2, 2, figsize=(12, 7))
fig.suptitle("Tablero de ventas · enero a junio", fontsize=16)
ax = ejes[0, 0]
ax.plot(por_mes.index, por_mes.values, marker="o")
ax.set_title(f"Ingreso por mes: creció {crecimiento:.0f}%")

ax = ejes[0, 1]
colores = ["#b0b0b0"] * len(por_sucursal)
colores[-1] = "#e4572e"
ax.barh(por_sucursal.index, por_sucursal.values, color=colores)
ax.set_title(f"{por_sucursal.index[-1]} es la sucursal que más vende")

ax = ejes[1, 0]
ax.bar(por_producto.index, por_producto.values)
ax.set_title("Unidades vendidas por producto")
ax = ejes[1, 1]
ax.axis("off")
ax.text(0.5, 0.55, f"{total:,}", fontsize=40, ha="center")
ax.text(0.5, 0.35, "ingreso del semestre", fontsize=14, ha="center")
fig.tight_layout()
fig.savefig("tablero.png", dpi=150)
print("Guardé tablero.png")
plt.show()
