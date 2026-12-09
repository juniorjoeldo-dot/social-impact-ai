import argparse
import json
from .indicators import calcular

def main():
    parser = argparse.ArgumentParser(description="Indicadores sociais")
    sub = parser.add_subparsers(dest="command", required=True)
    calc = sub.add_parser("calcular")
    calc.add_argument("arquivo")
    ai = sub.add_parser("sugerir")
    ai.add_argument("objetivo")
    args = parser.parse_args()
    if args.command == "calcular":
        with open(args.arquivo, encoding="utf-8") as f:
            print(json.dumps(calcular(json.load(f)), ensure_ascii=False, indent=2))
    else:
        from .ai import sugerir
        print(sugerir(args.objetivo))
