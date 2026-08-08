import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

import unittest

from libro import Libro
from usuario import Usuario
from prestamo import Prestamo


class TestPrestamo(unittest.TestCase):

    def setUp(self):
        self.libro = Libro(
            1,
            "Python desde Cero",
            "Juan Perez",
            2026,
            "PDF",
            "Programacion"
        )

        self.usuario = Usuario(
            1,
            "Carlos Perez",
            "carlos@gmail.com"
        )

        self.prestamo = Prestamo(
            1,
            self.usuario,
            self.libro
        )

    def test_realizar_prestamo(self):
        self.prestamo.realizar_prestamo()

        self.assertTrue(self.prestamo.activo)
        self.assertFalse(self.libro.disponible)

    def test_devolver_libro(self):
        self.prestamo.realizar_prestamo()
        self.prestamo.devolver_libro()

        self.assertFalse(self.prestamo.activo)
        self.assertTrue(self.libro.disponible)


if __name__ == "__main__":
    unittest.main()

def test_devolver_prestamo_inactivo(self):
    with self.assertRaises(ValueError):
        self.prestamo.devolver_libro()