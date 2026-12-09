# Publicação no PyPI

Antes de publicar, confirme a disponibilidade do nome social-impact-ai no PyPI e crie uma conta com autenticação de dois fatores. Não reutilize nomes de terceiros.

Em ambiente virtual, execute:

    python -m pip install -e .
    python -m unittest discover -s tests
    python -m pip install build twine
    python -m build
    python -m twine check dist/*

Após revisar os artefatos, publique primeiro no TestPyPI para validar a instalação. Para publicar oficialmente, configure um publicador confiável do PyPI ou um token de API local, nunca no repositório. Com credenciais autorizadas:

    python -m twine upload dist/*

Crie uma release GitHub v0.1.0 após a validação. A existência deste guia não implica que o pacote esteja publicado.
