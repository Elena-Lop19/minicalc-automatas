import unittest
import subprocess
import sys
from pathlib import Path

# Ubicación raíz del proyecto
RAIZ = Path(__file__).resolve().parent.parent


class TestMiniCalc(unittest.TestCase):

    # Verifica la posición exacta de una mayúscula inválida
    def test_error_mayuscula(self):
        self.verificar_error(
            "error_mayuscula.calc",
            "Línea 1, Columna 2"
        )

    # Ejecuta el compilador con un archivo de prueba
    def ejecutar(self, archivo):
        return subprocess.run(
            [
                sys.executable,
                str(RAIZ / "mini_calc.py"),
                str(RAIZ / "pruebas" / archivo)
            ],
            capture_output=True,
            text=True,
            cwd=RAIZ
        )

    # Comprueba que un programa válido sea aceptado
    def verificar_valido(self, archivo):
        resultado = self.ejecutar(archivo)
        self.assertEqual(resultado.returncode, 0)
        self.assertIn("sin errores", resultado.stdout)

    # Comprueba que un programa inválido sea rechazado
    def verificar_error(self, archivo, mensaje):
        resultado = self.ejecutar(archivo)
        salida = resultado.stdout + resultado.stderr

        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn(mensaje, salida)

    # Prueba del ejemplo oficial
    def test_ejemplo(self):
        self.verificar_valido("ejemplo.calc")

    # Prueba válida adicional
    def test_elena(self):
        self.verificar_valido("prueba_elena.calc")

    # Prueba de paréntesis anidados
    def test_parentesis_anidados(self):
        self.verificar_valido("parentesis_anidados.calc")

    # Prueba de carácter inválido
    def test_caracter_invalido(self):
        self.verificar_error("prueba_error.calc", "@")

    # Prueba de paréntesis faltante
    def test_error_parentesis(self):
        self.verificar_error(
            "error_parentesis.calc", "PUNCT_RPAREN"
        )

    # Prueba de punto y coma faltante
    def test_error_punto_coma(self):
        self.verificar_error(
            "error_punto_coma.calc", "PUNCT_SEMI"
        )
    
    # Verifica la posición exacta del fin del archivo
    def test_posicion_eof(self):
        self.verificar_error(
            "error_punto_coma.calc",
            "Línea 2, Columna 1"
        )

    # Prueba de identificador inválido
    def test_error_identificador(self):
        self.verificar_error(
            "error_identificador.calc", "identificador"
        )

    # Verificar el programa aportado por Tiago
    def test_tiago(self):
        self.verificar_valido("test_tiago.calc")

    # Verificar el programa aportado por Mauricio
    def test_mauricio(self):
        self.verificar_valido("prueba_Mauricio_Villalba.calc")

    # Verificar el programa aportado por Germán
    def test_german(self):
        self.verificar_valido("test_german.calc")


# Ejecuta todas las pruebas
if __name__ == "__main__":
    unittest.main(verbosity=2)