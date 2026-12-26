# Conversor de unidades
def celsius_a_fahrenheit(grados):
    return grados * 9 / 5 + 32


def km_a_millas(km):
    return km * 0.621371


def kg_a_libras(kg):
    return kg * 2.20462


CONVERSIONES = {
    "1": ("Celsius", "Fahrenheit", celsius_a_fahrenheit),
    "2": ("kilómetros", "millas", km_a_millas),
    "3": ("kilos", "libras", kg_a_libras),
}


def mostrar_menu():
    print("1) °C a °F  2) km a millas  3) kg a libras  4) Salir")


def pedir_numero(mensaje):
    return float(input(mensaje))


def main():
    while True:
        mostrar_menu()
        opcion = input("Opción: ")
        if opcion == "4":
            print("¡Hasta luego!")
            break
        if opcion not in CONVERSIONES:
            print("Opción no válida.")
            continue
        origen, destino, convertir = CONVERSIONES[opcion]
        valor = pedir_numero(f"Cantidad en {origen}: ")
        resultado = convertir(valor)
        print(f"{valor} {origen} = {resultado:.2f} {destino}")


main()
