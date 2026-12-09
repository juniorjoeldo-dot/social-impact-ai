# SocialImpact AI

Projeto de código aberto em fase inicial para apoiar organizações sociais na construção, monitoramento e avaliação de indicadores.

## Funcionalidades
- Cálculo de indicadores de alcance, execução e conclusão.
- Sugestão de indicadores personalizados com inteligência artificial, incluindo definição, fórmula, fonte e periodicidade.
- Metodologia de avaliação e dados demonstrativos fictícios.

## Como executar

Requer Python 3. Execute na raiz do repositório:

```bash
python src/indicators.py data/exemplo.json
python -m unittest discover -s tests
```

Para usar a IA, instale `pip install -r requirements.txt` e configure as variáveis de ambiente `OPENAI_API_KEY` e `OPENAI_MODEL` com uma chave válida e um modelo disponível para sua conta. Depois execute:

```bash
python src/suggest.py "Ampliar o acesso de jovens a oficinas de qualificação profissional"
```

A API pode gerar custos. Não inclua dados pessoais ou sensíveis. Revise as sugestões com especialistas e comunidades envolvidas. Indicadores de desempenho não demonstram, por si só, impacto causal.

## Público-alvo
ONGs, associações, pesquisadores, gestores e iniciativas comunitárias.

## Estado do projeto
Protótipo inicial, sem métricas de adoção ou impacto verificadas. A integração de IA exige configuração e validação com uma API real.

## Licença
MIT. Contribuições são bem-vindas.

## Biblioteca Python v0.1.0

Instale a partir de um clone do repositório:

```bash
python -m pip install .
```

```python
from social_impact_ai import percentual, taxa_retencao
print(percentual(80, 100))
print(taxa_retencao(20, 15))
```

Use `social-impact calcular data/exemplo.json` para calcular indicadores. Para sugestões por IA, instale `python -m pip install '.[ai]'`, configure as variáveis de ambiente descritas acima e execute `social-impact sugerir "Objetivo social"`.

Para testar, execute `python -m pip install -e .` e `python -m unittest discover -s tests`.

A versão 0.1.0 está em preparação para distribuição; não há publicação confirmada no PyPI. Consulte [o guia de publicação](docs/publicacao.md) e [como contribuir](CONTRIBUTING.md).
