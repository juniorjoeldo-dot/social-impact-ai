import unittest
from src.indicators import percentual, calcular

class TestIndicadores(unittest.TestCase):
    def test_percentual(self):
        self.assertEqual(percentual(80,100),80)
    def test_zero(self):
        self.assertIsNone(percentual(0,0))
    def test_negativo(self):
        with self.assertRaises(ValueError):
            percentual(-1,10)
    def test_calcular(self):
        self.assertEqual(calcular(dict(atendidos=80,meta_atendidos=100,atividades_realizadas=9,atividades_previstas=12,concluintes=60))['conclusao_percentual'],75)
