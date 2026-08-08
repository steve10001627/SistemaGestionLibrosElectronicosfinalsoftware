from biblioteca import Biblioteca
from libro import Libro
from libro_digital import LibroDigital
from usuario import Usuario
from categoria import Categoria
from prestamo import Prestamo
from reporte import Reporte


biblioteca = Biblioteca()


def cargar_datos_iniciales():
    categoria = Categoria(
        1,
        "Programacion",
        "Libros relacionados con desarrollo de software."
    )

    usuario = Usuario(
        1,
        "Carlos Perez",
        "carlos@gmail.com"
    )

    libro = LibroDigital(
        1,
        "Python desde Cero",
        "Juan Perez",
        2026,
        "PDF",
        "Programacion",
        25
    )

    biblioteca.agregar_categoria(categoria)
    biblioteca.agregar_usuario(usuario)
    biblioteca.agregar_libro(libro)


def listar_libros():
    print("\n========== LIBROS ==========")

    if not biblioteca.libros:
        print("No existen libros registrados.")
        return

    for libro in biblioteca.libros:
        print(
            f"ID: {libro.id_libro} | "
            f"{libro.mostrar_informacion()}"
        )

def registrar_libro():
    try:
        print("\n========== REGISTRAR LIBRO ==========")

        id_libro = int(input("ID del libro: "))
        titulo = input("Título: ")
        autor = input("Autor: ")
        anio = int(input("Año: "))
        formato = input("Formato (PDF/EPUB): ")
        categoria = input("Categoría: ")
        tamano = float(input("Tamaño en MB: "))

        libro = LibroDigital(
            id_libro,
            titulo,
            autor,
            anio,
            formato,
            categoria,
            tamano
        )

        biblioteca.agregar_libro(libro)

        print("\nLibro registrado correctamente.")

    except ValueError as error:
        print(f"\nError: {error}")

def registrar_usuario():
    try:
        print("\n========== REGISTRAR USUARIO ==========")

        id_usuario = int(input("ID del usuario: "))
        nombre = input("Nombre: ")
        correo = input("Correo: ")

        usuario = Usuario(
            id_usuario,
            nombre,
            correo
        )

        biblioteca.agregar_usuario(usuario)

        print("\nUsuario registrado correctamente.")

    except ValueError as error:
        print(f"\nError: {error}")

def buscar_libro():
    try:
        print("\n========== BUSCAR LIBRO ==========")

        id_libro = int(input("Ingrese el ID del libro: "))

        libro = biblioteca.buscar_libro(id_libro)

        if libro is None:
            print("\nNo se encontró el libro.")
            return

        print("\nLibro encontrado:")
        print(libro.mostrar_informacion())

    except ValueError:
        print("\nEl ID debe ser un número.")

def realizar_prestamo():
    try:
        print("\n========== REALIZAR PRÉSTAMO ==========")

        id_prestamo = int(input("ID del préstamo: "))
        id_usuario = int(input("ID del usuario: "))
        id_libro = int(input("ID del libro: "))

        usuario = biblioteca.buscar_usuario(id_usuario)
        libro = biblioteca.buscar_libro(id_libro)

        if usuario is None:
            print("\nEl usuario no existe.")
            return

        if libro is None:
            print("\nEl libro no existe.")
            return

        prestamo = Prestamo(
            id_prestamo,
            usuario,
            libro
        )

        prestamo.realizar_prestamo()

        biblioteca.agregar_prestamo(prestamo)

        print("\nPréstamo realizado correctamente.")

    except ValueError as error:
        print(f"\nError: {error}")

def devolver_libro():
    try:
        print("\n========== DEVOLVER LIBRO ==========")

        id_prestamo = int(input("ID del préstamo: "))

        prestamo_encontrado = None

        for prestamo in biblioteca.prestamos:
            if prestamo.id_prestamo == id_prestamo:
                prestamo_encontrado = prestamo
                break

        if prestamo_encontrado is None:
            print("\nEl préstamo no existe.")
            return

        prestamo_encontrado.devolver_libro()

        print("\nLibro devuelto correctamente.")

    except ValueError as error:
        print(f"\nError: {error}")

def mostrar_reporte():
    print(
        Reporte.generar_resumen(biblioteca)
    )

def mostrar_menu():
    print("""
========================================
 SISTEMA DE GESTIÓN DE LIBROS ELECTRÓNICOS
========================================

1. Registrar usuario
2. Registrar libro
3. Listar libros
4. Buscar libro
5. Realizar préstamo
6. Devolver libro
7. Generar reporte
8. Salir

========================================
""")

def ejecutar_sistema():
    cargar_datos_iniciales()

    while True:
        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_usuario()

        elif opcion == "2":
            registrar_libro()

        elif opcion == "3":
            listar_libros()

        elif opcion == "4":
            buscar_libro()

        elif opcion == "5":
            realizar_prestamo()

        elif opcion == "6":
            devolver_libro()

        elif opcion == "7":
            mostrar_reporte()

        elif opcion == "8":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción no válida.")


if __name__ == "__main__":
    ejecutar_sistema()