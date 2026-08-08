import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

import unittest

from usuario import Usuario
from biblioteca import Biblioteca


class TestUsuario(unittest.TestCase):

    def test_crear_usuario(self):
        usuario = Usuario(
            1,
            "Carlos Perez",
            "carlos@gmail.com"
        )

        self.assertEqual(usuario.nombre, "Carlos Perez")
        self.assertEqual(
            usuario.correo,
            "carlos@gmail.com"
        )

    def test_agregar_usuario_biblioteca(self):
        biblioteca = Biblioteca()

        usuario = Usuario(
            1,
            "Carlos Perez",
            "carlos@gmail.com"
        )

        biblioteca.agregar_usuario(usuario)

        self.assertEqual(len(biblioteca.usuarios), 1)


if __name__ == "__main__":
    unittest.main()