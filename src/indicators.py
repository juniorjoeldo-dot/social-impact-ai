import json
import sys

def percentual(n, d):
    if n < 0 or d < 0:
        raise ValueError('Valores devem ser não negativos')
    return round(100*n/d, 2) if d else None

def calcular(d):
    return {'alcance_percentual': percentual(d['atendidos'],d['meta_atendidos']), 'execucao_percentual': percentual(d['atividades_realizadas'],d['atividades_previstas']), 'conclusao_percentual': percentual(d['concluintes'],d['atendidos'])}

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as f:
        print(json.dumps(calcular(json.load(f)), ensure_ascii=False, indent=2))
