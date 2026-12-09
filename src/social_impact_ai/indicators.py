"""Indicadores descritivos de projetos sociais."""
from math import isfinite
from numbers import Real

def percentual(n, d):
    """Retorna percentual arredondado ou None se denominador zero."""
    for value in (n, d):
        if isinstance(value, bool) or not isinstance(value, Real) or not isfinite(value) or value < 0:
            raise ValueError("Valores devem ser números finitos não negativos")
    return round(100 * n / d, 2) if d else None

def taxa_retencao(iniciantes, ativos):
    """Percentual da coorte inicial que permanece ativa."""
    resultado = percentual(ativos, iniciantes)
    if ativos > iniciantes:
        raise ValueError("Ativos não podem superar a coorte inicial")
    return resultado

def calcular(dados):
    """Calcula alcance, execução e conclusão com dados agregados."""
    return {
        "alcance_percentual": percentual(dados["atendidos"], dados["meta_atendidos"]),
        "execucao_percentual": percentual(dados["atividades_realizadas"], dados["atividades_previstas"]),
        "conclusao_percentual": percentual(dados["concluintes"], dados["atendidos"]),
    }
