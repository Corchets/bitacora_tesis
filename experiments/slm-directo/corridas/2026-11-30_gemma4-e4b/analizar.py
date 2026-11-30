"""Gemma 4 E4B con la configuración de la evaluación final: exploración posterior. Ver README.md, con la regla.

Cambia solo el modelo: `gemma4:e4b-it-q4_K_M` en lugar de `gemma4:e2b-it-q4_K_M`, con el mismo prompt
(`c-consejos-corte-riesgo`), solo en las líneas de OTRA y cortando en el primer aviso. La referencia es E2B en la corrida
del mismo día (../2026-11-30_pedido-intencion/avisos.json, prompt `base`), que no vuelve a correr.

No corre modelos. Uso, desde esta carpeta:
    python -I analizar.py --datos CARPETA    # el ZIP de Colab descomprimido en CARPETA
"""

import argparse, importlib.util, json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('analizar_pedido_intencion', AQUI.parent / '2026-11-30_pedido-intencion' / 'analizar.py')
pi = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pi)

MODELO = 'gemma4:e4b-it-q4_K_M'
DIGEST = 'dc35e8d9c6061baa6f0fa870975ab6932e2542b579b13ea0f199fa4bb7300c9c'  # registro de Ollama, 2026-11-30; 6,6 GB
BASE, TANDAS, casos_de, e3 = pi.BASE, pi.TANDAS, pi.casos_de, pi.e3
PROMPTS = {'e4b': BASE}  # carpeta → prompt: una sola corrida por tanda
AVISOS_E2B = AQUI.parent / '2026-11-30_pedido-intencion' / 'avisos.json'
# La regla es la de la prueba de pedido por intención (pi.veredicto); además, la demora en el teléfono (README.md).


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--datos', required=True, type=Path)
    p.add_argument('--sin-control', action='store_true', help='solo para la prueba en seco: acepta corridas parciales')
    args = p.parse_args(argv)
    pi.MODELO, pi.DIGEST, pi.PROMPTS = MODELO, DIGEST, PROMPTS
    conjs, avs, control = pi.cargar(args.datos, estricto=not args.sin_control)
    e2b = json.loads(AVISOS_E2B.read_text(encoding='utf-8'))
    juntos = {}
    for tanda in conjs:
        propios = avs[tanda].get('e4b')
        if propios is None:
            juntos[tanda] = {}
            continue
        # La referencia, sobre los mismos casos que corrió E4B (en la prueba en seco son unos pocos).
        juntos[tanda] = {'base': {i: e2b[tanda]['base'].get(i) for i in propios}, 'e4b': propios}
    pi.informe(conjs, juntos, control, 'Gemma 4 E4B contra E2B: resultados (`base` es E2B, del mismo día)', ['e4b'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
