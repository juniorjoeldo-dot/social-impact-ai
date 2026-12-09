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
