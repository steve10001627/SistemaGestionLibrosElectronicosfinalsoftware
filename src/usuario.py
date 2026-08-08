from gestionable import Gestionable


class Usuario(Gestionable):

    def __init__(self, id_usuario, nombre, correo):
        self.__id_usuario = id_usuario
        self.__nombre = nombre
        self.__correo = correo

    @property
    def id_usuario(self):
        return self.__id_usuario

    @property
    def nombre(self):
        return self.__nombre

    @property
    def correo(self):
        return self.__correo

    def mostrar_informacion(self):
        return (
            f"ID: {self.__id_usuario} | "
            f"Nombre: {self.__nombre} | "
            f"Correo: {self.__correo}"
        )