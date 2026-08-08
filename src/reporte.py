class Reporte:

    @staticmethod
    def generar_resumen(biblioteca):

        total_libros = len(biblioteca.libros)
        total_usuarios = len(biblioteca.usuarios)
        total_categorias = len(biblioteca.categorias)
        total_prestamos = len(biblioteca.prestamos)

        libros_disponibles = len(
            biblioteca.listar_libros_disponibles()
        )

        libros_prestados = total_libros - libros_disponibles

        return (
            "\n========== REPORTE DEL SISTEMA ==========\n"
            f"Total de libros: {total_libros}\n"
            f"Libros disponibles: {libros_disponibles}\n"
            f"Libros prestados: {libros_prestados}\n"
            f"Total de usuarios: {total_usuarios}\n"
            f"Total de categorías: {total_categorias}\n"
            f"Total de préstamos: {total_prestamos}\n"
            "==========================================\n"
        )