# Repartir dulces sin que el programa truene


def pedir_entero(mensaje):
    while True:
        texto = input(mensaje)
        try:
            return int(texto)
        except ValueError:
            print(f"'{texto}' no es un número entero. Intenta otra vez.")


dulces = pedir_entero("Dulces a repartir: ")
ninos = pedir_entero("¿Entre cuántos niños?: ")

try:
    cada_uno = dulces // ninos
except ZeroDivisionError:
    print("No se puede repartir entre cero niños.")
else:
    print(f"A cada niño le tocan {cada_uno} y sobran {dulces % ninos}.")
finally:
    print("Gracias por usar el repartidor.")
