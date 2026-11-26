import unittest
import sys
from pathlib import Path

# Permitir importar el módulo desde la raíz del proyecto
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from afd import (
    ESTADO_INICIAL,
    ESTADO_ERROR,
    ESTADOS,
    ALFABETO,
    delta,
    es_final,
    obtener_token
)


class TestAFD(unittest.TestCase):

    # Procesar una cadena mediante las transiciones del AFD
    def procesar(self, cadena):
        estado = ESTADO_INICIAL

        for simbolo in cadena:
            estado = delta(estado, simbolo)

        return estado

    # Verificar el estado inicial
    def test_estado_inicial(self):
        self.assertFalse(es_final(ESTADO_INICIAL))

    # Verificar todos los identificadores válidos
    def test_identificadores(self):
        for letra in "abcdefghijklmnopqrstuvwxyz":
            with self.subTest(letra=letra):
                estado = self.procesar(letra)
                self.assertEqual(obtener_token(estado), "ID")

    # Verificar la palabra reservada print
    def test_print(self):
        estado = self.procesar("print")
        self.assertEqual(estado, "qPRINT")
        self.assertEqual(obtener_token(estado), "KW_PRINT")

    # Verificar palabras no permitidas
    def test_identificadores_invalidos(self):
        for cadena in ("ab", "pr", "pri", "prin", "printa"):
            with self.subTest(cadena=cadena):
                self.assertFalse(es_final(self.procesar(cadena)))

    # Verificar literales numéricos
    def test_numeros(self):
        for cadena in ("0", "5", "123", "2026"):
            with self.subTest(cadena=cadena):
                self.assertEqual(
                    obtener_token(self.procesar(cadena)), "NUM"
                )

    # Verificar operadores y delimitadores
    def test_simbolos(self):
        simbolos = {
            "=": "OP_ASSIGN",
            "+": "OP_ADD",
            "-": "OP_SUB",
            "*": "OP_MUL",
            "/": "OP_DIV",
            "(": "PUNCT_LPAREN",
            ")": "PUNCT_RPAREN",
            ";": "PUNCT_SEMI"
        }

        for simbolo, token in simbolos.items():
            with self.subTest(simbolo=simbolo):
                self.assertEqual(
                    obtener_token(self.procesar(simbolo)), token
                )

    # Verificar caracteres fuera del alfabeto
    def test_caracteres_invalidos(self):
        for simbolo in ("@", "$", "A", "#"):
            self.assertEqual(
                self.procesar(simbolo), ESTADO_ERROR
            )

    # Verificar el comportamiento del estado sumidero
    def test_estado_sumidero(self):
        for simbolo in ALFABETO:
            self.assertEqual(
                delta(ESTADO_ERROR, simbolo), ESTADO_ERROR
            )

    # Verificar que la función de transición sea total
    def test_transiciones_completas(self):
        for estado in ESTADOS:
            for simbolo in ALFABETO:
                self.assertIn(delta(estado, simbolo), ESTADOS)


if __name__ == "__main__":
    unittest.main(verbosity=2)