import os
import sys
from openai import OpenAI

def sugerir(objetivo):
    return OpenAI().responses.create(model=os.environ['OPENAI_MODEL'], instructions='Sugira indicadores sociais em português, com definição, fórmula, fonte, periodicidade e limitações. Não invente resultados nem solicite dados pessoais. Diferencie alcance, resultado e impacto causal.', input=objetivo).output_text

if __name__ == '__main__':
    print(sugerir(' '.join(sys.argv[1:])))
