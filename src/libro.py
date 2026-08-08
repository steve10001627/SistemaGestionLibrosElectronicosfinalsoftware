from gestionable import Gestionable


class Libro(Gestionable):

    def __init__(self, id_libro, titulo, autor, anio, formato, categoria):
        self.__id_libro = id_libro
        self.__titulo = titulo
        self.__autor = autor
        self.__anio = anio
        self.__formato = formato
        self.__categoria = categoria
        self.__disponible = True

    @property
    def id_libro(self):
        return self.__id_libro

    @property
    def titulo(self):
        return self.__titulo

    @property
    def autor(self):
        return self.__autor

    @property
    def disponible(self):
        return self.__disponible

    def prestar(self):
        if not self.__disponible:
            raise ValueError("El libro no está disponible.")

        self.__disponible = False

    def devolver(self):
        self.__disponible = True

    def mostrar_informacion(self):
        estado = "Disponible" if self.__disponible else "Prestado"

        return (
            f"{self.__titulo} - {self.__autor} "
            f"({self.__anio}) - {self.__formato} - {estado}"
        )