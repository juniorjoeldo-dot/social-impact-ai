import os

def sugerir(objetivo: str) -> str:
    """Sugere indicadores; requer extra ai e credenciais configuradas."""
    from openai import OpenAI
    if not objetivo.strip():
        raise ValueError("Informe um objetivo")
    return OpenAI().responses.create(
        model=os.environ["OPENAI_MODEL"],
        instructions="Sugira indicadores sociais com fórmula, fonte, periodicidade e limitações. Não invente resultados. Diferencie alcance e impacto causal. Não solicite dados pessoais.",
        input=objetivo,
    ).output_text
