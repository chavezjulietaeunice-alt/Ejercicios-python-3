# Lista donde guardamos las tareas
tareas = []

while True:
    print("\n--- MENÚ ---")
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Salir")

    opcion = input("Elija una opción: ")

    if opcion == "1":
        # Pedimos datos de la tarea
        descripcion = input("Descripción: ")
        fecha = input("Fecha límite: ")
        prioridad = input("Prioridad (alta/media/baja): ")

        # Creamos un diccionario
        tarea = {
            "descripcion": descripcion,
            "fecha": fecha,
            "prioridad": prioridad
        }

        # Agregamos a la lista
        tareas.append(tarea)
        print("Tarea agregada.")

    elif opcion == "2":
        print("\n--- LISTA DE TAREAS ---")
        for t in tareas:
            print("Descripción:", t["descripcion"])
            print("Fecha:", t["fecha"])
            print("Prioridad:", t["prioridad"])
            print("-----")

    elif opcion == "3":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida.")