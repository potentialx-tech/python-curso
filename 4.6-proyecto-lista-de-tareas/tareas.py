# Lista de tareas en la consola
tareas = []

while True:
    print("1) Ver  2) Agregar  3) Marcar  4) Borrar  5) Salir")
    opcion = input("Opción: ")

    if opcion == "1":
        if len(tareas) == 0:
            print("No tienes tareas.")
        for i in range(len(tareas)):
            if tareas[i]["hecha"]:
                casilla = "[x]"
            else:
                casilla = "[ ]"
            texto = tareas[i]["texto"]
            print(f"{i + 1}. {casilla} {texto}")

    elif opcion == "2":
        texto = input("Nueva tarea: ")
        tareas.append({"texto": texto, "hecha": False})
        print("Tarea agregada.")

    elif opcion == "3":
        numero = int(input("Número de tarea: "))
        if 1 <= numero <= len(tareas):
            tareas[numero - 1]["hecha"] = True
            print("¡Bien hecho!")
        else:
            print("Ese número no existe.")

    elif opcion == "4":
        numero = int(input("Número de tarea: "))
        if 1 <= numero <= len(tareas):
            borrada = tareas.pop(numero - 1)
            print("Borraste:", borrada["texto"])
        else:
            print("Ese número no existe.")

    elif opcion == "5":
        print("¡Hasta luego!")
        break

    else:
        print("Opción no válida.")
