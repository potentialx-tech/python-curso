import calificaciones
from utilidades.formato import encabezado

encabezado("Boleta de Ana")
notas = [8, 7, 9, 6]
final = calificaciones.promedio(notas)
print(f"Promedio: {final:.2f}")
if calificaciones.aprobo(final):
    print("Resultado: aprobada")
else:
    print("Resultado: reprobada")
