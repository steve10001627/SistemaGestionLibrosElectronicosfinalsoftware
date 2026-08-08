from gestionable import Gestionable


class Categoria(Gestionable):

    def __init__(self, id_categoria, nombre, descripcion):
        self.__id_categoria = id_categoria
        self.__nombre = nombre
        self.__descripcion = descripcion

    @property
    def id_categoria(self):
        return self.__id_categoria

    @property
    def nombre(self):
        return self.__nombre

    def mostrar_informacion(self):
        return (
            f"ID: {self.__id_categoria} | "
            f"Categoría: {self.__nombre} | "
            f"{self.__descripcion}"
        )