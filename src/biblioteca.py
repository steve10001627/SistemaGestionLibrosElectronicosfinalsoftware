class Biblioteca:

    def __init__(self):
        self.__libros = []
        self.__usuarios = []
        self.__categorias = []
        self.__prestamos = []

    @property
    def libros(self):
        return self.__libros

    @property
    def usuarios(self):
        return self.__usuarios

    @property
    def categorias(self):
        return self.__categorias

    @property
    def prestamos(self):
        return self.__prestamos

    def agregar_libro(self, libro):
        if any(
            existente.id_libro == libro.id_libro
            for existente in self.__libros
        ):
            raise ValueError("El libro ya existe.")

        self.__libros.append(libro)

    def agregar_usuario(self, usuario):
        if any(
            existente.id_usuario == usuario.id_usuario
            for existente in self.__usuarios
        ):
            raise ValueError("El usuario ya existe.")

        self.__usuarios.append(usuario)

    def agregar_categoria(self, categoria):
        if any(
            existente.id_categoria == categoria.id_categoria
            for existente in self.__categorias
        ):
            raise ValueError("La categoría ya existe.")

        self.__categorias.append(categoria)

    def agregar_prestamo(self, prestamo):
        self.__prestamos.append(prestamo)

    def buscar_libro(self, id_libro):
        return next(
            (
                libro
                for libro in self.__libros
                if libro.id_libro == id_libro
            ),
            None
        )

    def buscar_usuario(self, id_usuario):
        return next(
            (
                usuario
                for usuario in self.__usuarios
                if usuario.id_usuario == id_usuario
            ),
            None
        )

    def listar_libros_disponibles(self):
    # La comprensión de lista permite filtrar únicamente
    # los libros cuyo estado sea disponible.
        return [
            libro
            for libro in self.__libros
            if libro.disponible
        ]