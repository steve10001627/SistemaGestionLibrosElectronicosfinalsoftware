from libro import Libro


class LibroDigital(Libro):

    def __init__(
        self,
        id_libro,
        titulo,
        autor,
        anio,
        formato,
        categoria,
        tamano_mb
    ):
        super().__init__(
            id_libro,
            titulo,
            autor,
            anio,
            formato,
            categoria
        )

        self.__tamano_mb = tamano_mb

    @property
    def tamano_mb(self):
        return self.__tamano_mb

    def mostrar_informacion(self):
        informacion = super().mostrar_informacion()

        return f"{informacion} - {self.__tamano_mb} MB"