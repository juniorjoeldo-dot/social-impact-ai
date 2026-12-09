import unittest
from social_impact_ai import percentual, calcular, taxa_retencao

class TestPackage(unittest.TestCase):
    def test_rate(self):
        self.assertEqual(percentual(80, 100), 80)
    def test_zero(self):
        self.assertIsNone(percentual(0, 0))
    def test_invalid(self):
        for value in (-1, float("nan"), float("inf"), True, "10"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                percentual(value, 100)
    def test_retention(self):
        self.assertEqual(taxa_retencao(20, 15), 75)
        with self.assertRaises(ValueError):
            taxa_retencao(10, 11)
    def test_calcular(self):
        self.assertEqual(calcular(dict(atendidos=80, meta_atendidos=100, atividades_realizadas=9, atividades_previstas=12, concluintes=60)), dict(alcance_percentual=80, execucao_percentual=75, conclusao_percentual=75))
