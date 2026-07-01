

def buscar_prestamo(prestamos, codigo):
    for i in range(len(prestamos)):
        if prestamos[i]["codigo_prestamo"] == codigo:
            return i
    return -1


def validar_codigo(prestamos):
    while True:
        codigo = input("Ingrese código del préstamo: ")

        if len(codigo) != 6:
            print("Error: Debe tener exactamente 6 caracteres.")
            continue

        if codigo[0] != "P":
            print("Error: Debe comenzar con la letra P.")
            continue

        if " " in codigo:
            print("Error: No puede contener espacios.")
            continue

        if buscar_prestamo(prestamos, codigo) != -1:
            print("Error: El código ya existe.")
            continue

        return codigo


def validar_titulo():
    while True:
        titulo = input("Ingrese título del libro: ")

        if len(titulo) < 5:
            print("Error: Debe tener al menos 5 caracteres.")
            continue

        if titulo.isdigit():
            print("Error: No puede estar compuesto solo por números.")
            continue

        return titulo


def validar_categoria():
    while True:
        categoria = input(
            "Ingrese categoría (A=Académico, L=Literatura, C=Ciencia): "
        ).upper()

        if categoria in ["A", "L", "C"]:
            return categoria

        print("Error: Categoría inválida.")


def validar_dias():
    while True:
        try:
            dias = int(input("Ingrese días de préstamo: "))

            if 1 <= dias <= 30:
                return dias

            print("Error: Debe estar entre 1 y 30.")

        except ValueError:
            print("Error: Debe ingresar un número entero.")


def validar_multa():
    while True:
        try:
            multa = float(input("Ingrese multa pendiente: "))

            if multa >= 0:
                return multa

            print("Error: Debe ser mayor o igual a 0.")

        except ValueError:
            print("Error: Debe ingresar un valor numérico.")



def registrar_prestamo(prestamos):
    codigo = validar_codigo(prestamos)
    titulo = validar_titulo()
    categoria = validar_categoria()
    dias = validar_dias()
    multa = validar_multa()

    prestamo = {
        "codigo_prestamo": codigo,
        "titulo_libro": titulo,
        "categoria": categoria,
        "dias_prestamo": dias,
        "multa_pendiente": multa,
        "seguimiento": False
    }

    prestamos.append(prestamo)

    print("Préstamo registrado correctamente.")


def buscar_prestamo_menu(prestamos):
    codigo = input("Ingrese código a buscar: ")

    posicion = buscar_prestamo(prestamos, codigo)

    if posicion != -1:
        print(f"Préstamo encontrado en la posición {posicion}.")
    else:
        print("El préstamo no existe.")


def eliminar_prestamo(prestamos):
    codigo = input("Ingrese código a eliminar: ")

    posicion = buscar_prestamo(prestamos, codigo)

    if posicion != -1:
        prestamos.pop(posicion)
        print("Préstamo eliminado correctamente.")
    else:
        print("El préstamo no existe.")


def actualizar_seguimiento(prestamos):
    for prestamo in prestamos:

        if prestamo["multa_pendiente"] >= 5000:
            prestamo["seguimiento"] = True
        else:
            prestamo["seguimiento"] = False

    print("Seguimiento actualizado correctamente.")


def mostrar_prestamos(prestamos):
    if len(prestamos) == 0:
        print("No existen préstamos registrados.")
        return

    print("\n=== LISTADO DE PRÉSTAMOS ===")

    for i, prestamo in enumerate(prestamos, start=1):
        print(f"\nPréstamo {i}")
        print("Código:", prestamo["codigo_prestamo"])
        print("Título:", prestamo["titulo_libro"])

        if prestamo["categoria"] == "A":
            categoria = "Académico"
        elif prestamo["categoria"] == "L":
            categoria = "Literatura"
        else:
            categoria = "Ciencia"

        print("Categoría:", categoria)
        print("Días préstamo:", prestamo["dias_prestamo"])
        print("Multa pendiente:", prestamo["multa_pendiente"])
        print("Seguimiento:", prestamo["seguimiento"])



def menu():
    prestamos = []

    while True:

        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Registrar préstamo")
        print("2. Buscar préstamo")
        print("3. Eliminar préstamo")
        print("4. Actualizar seguimiento")
        print("5. Mostrar préstamos")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_prestamo(prestamos)

        elif opcion == "2":
            buscar_prestamo_menu(prestamos)

        elif opcion == "3":
            eliminar_prestamo(prestamos)

        elif opcion == "4":
            actualizar_seguimiento(prestamos)

        elif opcion == "5":
            mostrar_prestamos(prestamos)

        elif opcion == "6":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")
