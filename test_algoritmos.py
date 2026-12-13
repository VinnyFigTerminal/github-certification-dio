import unittest
from unittest.mock import patch

import algoritmos as app


class TestAlgoritmos(unittest.TestCase):
    def test_concatenar(self):
        self.assertEqual(app.concatenar("DIO ", "2026"), "DIO 2026")
        self.assertEqual(app.concatenar("", "01"), "01")

    def test_repetir(self):
        self.assertEqual(app.repetir("Oi", 3), "OiOiOi")
        self.assertEqual(app.repetir("Oi", 0), "")
        with self.assertRaises(ValueError):
            app.repetir("Oi", -1)

    def test_calculadora(self):
        for sinal, esperado in [("+", 9), ("-", 5), ("*", 14), ("/", 3.5)]:
            with self.subTest(sinal=sinal):
                self.assertEqual(app.calcular(7, sinal, 2), esperado)
        self.assertEqual(app.calcular(7, "+", 0), 7)

    def test_operacoes_invalidas(self):
        for sinal in ("/", "^"):
            with self.assertRaises(ValueError):
                app.calcular(5, sinal, 0)

    def test_paridade(self):
        self.assertEqual(app.paridade(0), "par")
        self.assertEqual(app.paridade(-3), "ímpar")
        self.assertEqual(app.paridade(8), "par")

    def test_media(self):
        self.assertAlmostEqual(app.media(7, 8, 10), 25 / 3)

    def test_palindromo(self):
        self.assertTrue(app.palindromo("Ame a ema!"))
        self.assertTrue(app.palindromo("Socorram-me, subi no ônibus em Marrocos!"))
        self.assertTrue(app.palindromo("121"))
        self.assertFalse(app.palindromo("Python"))
        with self.assertRaises(ValueError):
            app.palindromo("...")

    def test_menu(self):
        casos = [("1", ["A", "B"], "AB"), ("2", ["X", "2"], "XX"),
                 ("3", ["5", "/", "2"], 2.5), ("4", ["-4"], "par"),
                 ("5", ["7,5", "8", "8,5"], "8,00"), ("6", ["ovo"], "Sim")]
        for opcao, dados, esperado in casos:
            with self.subTest(opcao=opcao), patch("builtins.input", side_effect=dados):
                self.assertEqual(app.executar(opcao), esperado)

    def test_entradas_invalidas(self):
        for opcao, dado in [("4", "1.5"), ("5", "nan"), ("5", "abc"), ("7", "")]:
            with patch("builtins.input", return_value=dado), self.assertRaises(ValueError):
                app.executar(opcao)

    def test_recuperacao_apos_erro(self):
        with patch("builtins.input", side_effect=["4", "abc", "4", "2", "0"]):
            with patch("builtins.print") as saida:
                app.main()
                saida.assert_any_call("Resultado:", "par")


if __name__ == "__main__":
    unittest.main()
