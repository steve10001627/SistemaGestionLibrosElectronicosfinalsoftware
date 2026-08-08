import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

import unittest

from libro import Libro


class TestLibro(unittest.TestCase):

    def test_libro_inicia_disponible(self):
        libro = Libro(
            1,
            "Python desde Cero",
            "Juan Perez",
            2026,
            "PDF",
            "Programacion"
        )

        self.assertTrue(libro.disponible)



    def test_prestar_libro(self):
        libro = Libro(
            1,
            "Python desde Cero",
            "Juan Perez",
            2026,
            "PDF",
            "Programacion"
        )

        libro.prestar()

        self.assertFalse(libro.disponible)


     

if __name__ == "__main__":
    unittest.main()

