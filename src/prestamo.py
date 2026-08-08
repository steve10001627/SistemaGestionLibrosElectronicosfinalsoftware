from gestionable import Gestionable


class Prestamo(Gestionable):

    def __init__(self, id_prestamo, usuario, libro):
        self.__id_prestamo = id_prestamo
        self.__usuario = usuario
        self.__libro = libro
        self.__activo = False

    @property
    def id_prestamo(self):
        return self.__id_prestamo

    @property
    def usuario(self):
        return self.__usuario

    @property
    def libro(self):
        return self.__libro

    @property
    def activo(self):
        return self.__activo

    def realizar_prestamo(self):
    # Se verifica que el préstamo no esté activo antes
    # de cambiar el estado de disponibilidad del libro.
        if self.__activo:
            raise ValueError("El préstamo ya se encuentra activo.")

        self.__libro.prestar()
        self.__activo = True

    def devolver_libro(self):
        if not self.__activo:
            raise ValueError("El préstamo no se encuentra activo.")

        self.__libro.devolver()
        self.__activo = False

    def mostrar_informacion(self):
        estado = "Activo" if self.__activo else "Finalizado"

        return (
            f"Préstamo #{self.__id_prestamo} | "
            f"Usuario: {self.__usuario.nombre} | "
            f"Libro: {self.__libro.titulo} | "
            f"Estado: {estado}"
        )