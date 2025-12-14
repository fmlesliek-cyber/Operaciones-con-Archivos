

# Programa: Operaciones con archivos de texto

# Permite crear, guardar, leer y actualizar registros

# variable para el nombre del archivo
ARCHIVO = "registros.txt"

def crear_archivo():
    try:
        with open(ARCHIVO, "x", encoding="utf-8"): 
            pass
        print("Archivo creado correctamente.\n")
    except FileExistsError:
        print("El archivo ya existe.\n")


def guardar_registro():
    nombre = input("Nombre: ")
    matricula = input("Matrícula: ")
    correo = input("Correo: ")
    telefono = input("Teléfono: ")

    with open(ARCHIVO, "a", encoding="utf-8") as f:
        f.write(f"NOMBRE: {nombre}\n")
        f.write(f"MATRICULA: {matricula}\n")
        f.write(f"CORREO: {correo}\n")
        f.write(f"TELEFONO: {telefono}\n")
        f.write("\n")

    print("Registro guardado correctamente.\n")


def leer_archivo():
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            contenido = f.read()
            print("\n--- CONTENIDO DEL ARCHIVO ---")
            print(contenido)
    except FileNotFoundError:
        print("El archivo no existe.\n")


def actualizar_nombre():
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        nombre_buscar = input("Nombre a buscar: ")
        nombre_nuevo = input("Nuevo nombre: ")

        actualizado = False
        for i in range(len(lineas)):
            if lineas[i].strip() == f"NOMBRE: {nombre_buscar}":
                lineas[i] = f"NOMBRE: {nombre_nuevo}\n"
                actualizado = True
                break

        if actualizado:
            with open(ARCHIVO, "w", encoding="utf-8") as f:
                f.writelines(lineas)
            print("Nombre actualizado correctamente.\n")
        else:
            print("Nombre no encontrado.\n")

    except FileNotFoundError:
        print("El archivo no existe.\n")


while True:
    print("===== MENÚ DE OPCIONES =====")
    print("1. Crear archivo")
    print("2. Guardar registros")
    print("3. Leer archivo")
    print("4. Actualizar nombre")
    print("5. Cerrar")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        crear_archivo()
    elif opcion == "2":
        guardar_registro()
    elif opcion == "3":
        leer_archivo()
    elif opcion == "4":
        actualizar_nombre()
    elif opcion == "5":
        print("Programa finalizado.")
        break
    else:
        print("Opción no válida.\n")
