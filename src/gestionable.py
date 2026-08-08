from abc import ABC, abstractmethod


class Gestionable(ABC):

    @abstractmethod
    def mostrar_informacion(self):
        pass