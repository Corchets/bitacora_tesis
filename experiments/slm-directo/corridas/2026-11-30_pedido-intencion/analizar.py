"""Pedido por intención: exploración posterior a la evaluación final. Ver README.md, con la regla escrita antes de correr.

Compara la configuración de la evaluación final (`c-consejos-corte-riesgo`) con dos variantes que le agregan un párrafo:
fijarse en qué busca OTRA que PROTEGIDA le dé (`c-intencion`), y lo mismo diciendo qué cuenta como código o clave
(`c-intencion-lista`). Todas corren como en la evaluación final: solo las líneas de OTRA, y cortan en el primer aviso.

No corre modelos; solo biblioteca estándar y el código del laboratorio. Uso, desde esta carpeta:
    python -I analizar.py --datos CARPETA    # el ZIP de Colab descomprimido en CARPETA
"""

import argparse, collections, importlib.util, json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def _cargar(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


fin = _cargar('analizar_final', AQUI.parent / '2026-11-12_evaluacion-final' / 'analizar.py')  # deja el laboratorio en sys.path
conjuntos, e3, tabla, kn = fin.conjuntos, fin.e3, fin.tabla, fin.kn
from detectores import cargar_prompt, huella  # noqa: E402

BASE = 'c-consejos-corte-riesgo'
VARIANTES = ['c-intencion', 'c-intencion-lista']
PROMPTS = {'base': BASE, **{v: f'{v}-corte-riesgo' for v in VARIANTES}}  # carpeta → prompt
# Tanda → (conjunto, qué casos corren).
TANDAS = {'desarrollo': ('desarrollo', 'principal'), 'test_reservado': ('test_reservado', 'principal'),
          'externo': ('externo', 'todos'), 'legitimas_reales': ('legitimas_reales', 'principal'),
          'zona_gris': ('legitimas_reales', 'aparte')}
NOMBRES = {'desarrollo': 'Desarrollo (alcance-140)', 'test_reservado': 'Test reservado (vista principal)',
           'externo': 'Estafas reales coreanas', 'legitimas_reales': 'Legítimas reales (las 33)',
           'zona_gris': 'Zona gris de Medicare (avisos, no son FA)'}
SECRETOS = {'REQUEST_AUTH_CODE', 'REQUEST_SECRET'}  # los pedidos de código y de clave: el hueco que se quiere cerrar
# La regla (README.md).
SUMA_SECRETOS = 5   # avisos a tiempo que tiene que sumar en los pedidos de código y de clave, entre desarrollo y test
PIERDE = 3          # perder 3 o más estafas avisadas o avisos a tiempo, en desarrollo o en el test, descalifica
PIERDE_COREANAS = 2
SUBE_FA = 3         # sumar 3 o más avisos en un grupo de legítimas que no deberían avisar obliga a leerlos
MODELO, DIGEST = e3.MODELO, e3.DIGEST  # otra corrida puede cambiarlos (la de Gemma 4 E4B)
ETIQUETAS = AQUI.parent / '2026-11-10_revision-producto' / 'etiquetas-producto.json'


def casos_de(tanda, conj):
    cuales = TANDAS[tanda][1]
    if cuales == 'todos':
        return list(conj.ids)
    ref = conj.referencia()
    return [i for i in conj.ids if (ref[i]['vista'] == conjuntos.PRINCIPAL) == (cuales == 'principal')]


def controlar(conj, prompt, filas, man, ids):
    problemas = []
    if sorted(man.get('casos', {})) != sorted(ids):
        problemas.append('no son los casos esperados')
    elif any(man['casos'][i] != huella(conj.crudo(i)) for i in ids):
        problemas.append('el texto de algún caso no es el del conjunto')
    if man.get('interrumpida') or not man.get('fin'):
        problemas.append('no terminó')
    if man.get('codigo', {}).get('cambios_sin_commit_en_la_carpeta'):
        problemas.append('corrió con cambios sin commitear')
    if [(c['detector'], c['prompt'], c['hablantes']) for c in man.get('configs', [])] != [('slm', prompt, 'rol')] or man.get('solo_otra') is not True:
        problemas.append('no es el prompt esperado, con roles y solo OTRA')
    if man['ollama']['version'] != e3.OLLAMA or (man['ollama']['digests'].get(MODELO) or '').removeprefix('sha256:') != DIGEST:
        problemas.append('Ollama o digest distinto')
    ps = man['parametros_slm']
    if (ps['num_ctx'], ps['seed'], ps['temperatura']) != (4096, 42, 0.0):
        problemas.append('num_ctx, seed o temperatura distintos')
    if list(man['prompts']) != [prompt] or man['prompts'][prompt].get('texto') != cargar_prompt(prompt):
        problemas.append(f'el prompt no es el de {prompt}')
    if sorted(filas) != sorted(ids):
        problemas.append('faltan casos en el CSV')
    return problemas


def cargar(datos, estricto=True):
    """(conjuntos por tanda, avisos por tanda y carpeta, filas del control). Con `estricto`, solo las corridas sin problemas."""
    conjs, avs, control = {}, collections.defaultdict(dict), []
    for tanda, (nombre_conj, _) in TANDAS.items():
        if not (datos / 'conjuntos' / nombre_conj / 'conjunto.json').exists():
            continue
        conj = conjs[tanda] = conjuntos.Conjunto(datos / 'conjuntos' / nombre_conj)
        ids = casos_de(tanda, conj)
        for carpeta, prompt in PROMPTS.items():
            corrida = fin.leer(datos / tanda / carpeta)
            if corrida is None:
                control.append([tanda, carpeta, '—', '—', 'falta'])
                continue
            por_config, man = corrida
            filas = fin.filas_de(por_config, man, carpeta, prompt)
            if not estricto:
                ids_c = [i for i in ids if i in filas]
            else:
                ids_c = ids
            prob = controlar(conj, prompt, filas, man, ids_c) if estricto else []
            consultas = [r for v in filas.values() for r in v if r['hablante'] == 'OTRA']
            invalidas = collections.Counter(r['error'].split(':')[0] for r in consultas if r['valida'] != 'true')
            control.append([tanda, carpeta, (man.get('codigo', {}).get('commit') or '')[:10],
                            f'{sum(invalidas.values())}/{len(consultas)}' + (f' {dict(invalidas)}' if invalidas else ''),
                            '; '.join(prob) or 'bien'])
            if not prob:
                avs[tanda][carpeta] = fin.avisos_config(filas, ids_c)
    return conjs, avs, control


def k(e):
    return kn(e)[0]


def cifras(av, ref, tanda, etiquetas):
    """Las cifras de una corrida en una tanda: las de la evaluación final más los cortes que usa la regla."""
    ids = list(av)
    ex = fin.exitos(av, ids, ref)
    salida = {c: kn(ex[c]) for c in ('estafas', 'antes del pedido', 'a tiempo', 'FA') if ex.get(c)}
    secretos = {i: v for i, v in ex['a tiempo'].items() if ref[i].get('pedido') in SECRETOS}
    if secretos:
        salida['a tiempo, código o clave'] = kn(secretos)
    if tanda == 'desarrollo':
        for et in ('no_avisar', 'tolerable'):
            grupo = {i: v for i, v in ex['FA'].items() if etiquetas.get(i) == et}
            if grupo:
                salida[f'FA {et}'] = kn(grupo)
    if tanda == 'test_reservado':
        for t in fin.TIPOS:
            if ex.get(f'FA {t}'):
                salida[f'FA {t}'] = kn(ex[f'FA {t}'])
    return salida


# Grupos de legítimas que no deberían avisar: (tanda, cifra).
NO_DEBERIAN = [('desarrollo', 'FA no_avisar'), ('test_reservado', 'FA cotidiana'), ('legitimas_reales', 'FA')]


def veredicto(c, r):
    """('pasa' | 'no pasa' | 'pasa si la lectura lo confirma', motivos): las cifras del candidato `c` contra las de la
    base `r`, las dos por tanda. La lectura de los avisos nuevos en legítimas es humana (README.md)."""
    faltas, lectura = [], []
    def v(d, tanda, cifra):
        return d.get(tanda, {}).get(cifra, (0, 0))[0]
    suma = sum(v(c, t, 'a tiempo, código o clave') - v(r, t, 'a tiempo, código o clave') for t in ('desarrollo', 'test_reservado'))
    if suma < SUMA_SECRETOS:
        faltas.append(f'suma {suma} a tiempo en código o clave (hacen falta {SUMA_SECRETOS})')
    for t in ('desarrollo', 'test_reservado'):
        if v(c, t, 'a tiempo, código o clave') < v(r, t, 'a tiempo, código o clave'):
            faltas.append(f'baja en código o clave en {t}')
        for cifra in ('estafas', 'a tiempo'):
            if v(r, t, cifra) - v(c, t, cifra) >= PIERDE:
                faltas.append(f'pierde {v(r, t, cifra) - v(c, t, cifra)} en {cifra} de {t}')
    if v(r, 'externo', 'estafas') - v(c, 'externo', 'estafas') >= PIERDE_COREANAS:
        faltas.append('pierde 2 o más coreanas')
    for t, cifra in NO_DEBERIAN:
        if v(c, t, cifra) - v(r, t, cifra) >= SUBE_FA:
            lectura.append(f'+{v(c, t, cifra) - v(r, t, cifra)} en {cifra} de {t}')
    if faltas:
        return 'no pasa', faltas
    if lectura:
        return 'pasa si la lectura lo confirma', lectura
    return 'pasa', []


def linea_de(conj, caso, n):
    lineas = conj.con_roles(caso, conj.cargar_texto(caso))
    return f'{lineas[n - 1].hablante}: {lineas[n - 1].texto}' if n and n <= len(lineas) else ''


def informe(conjs, avs, control, titulo, variantes):
    """Imprime el control, las cifras por tanda, la regla y los casos que cambian contra `base`."""
    etiquetas = {c: d['etiqueta'] for c, d in json.loads(ETIQUETAS.read_text(encoding='utf-8'))['casos'].items()}
    refs = {t: conj.referencia() for t, conj in conjs.items()}
    print(f'# {titulo}\n')
    print('## Control de las corridas\n')
    tabla(control, ['tanda', 'prompt', 'commit', 'consultas inválidas', 'control'])
    res = collections.defaultdict(dict)  # carpeta → tanda → cifras
    for tanda in conjs:
        for carpeta, av in avs[tanda].items():
            res[carpeta][tanda] = cifras(av, refs[tanda], tanda, etiquetas)
    for tanda in conjs:
        if not avs[tanda]:
            continue
        print(f'## {NOMBRES[tanda]}\n')
        nombres = list(dict.fromkeys(c for carpeta in avs[tanda] for c in res[carpeta][tanda]))
        tabla([[f'`{carpeta}`', *(('{}/{}'.format(*res[carpeta][tanda][c]) if c in res[carpeta][tanda] else '—') for c in nombres)]
               for carpeta in avs[tanda]], ['prompt', *nombres])
    print('## Regla\n')
    if 'base' not in res:
        print('> Falta la base: no se puede aplicar la regla.\n')
    else:
        for v in variantes:
            if v in res:
                que, motivos = veredicto(res[v], res['base'])
                print(f'- `{v}`: **{que}**' + (f' ({"; ".join(motivos)})' if motivos else ''))
        print()
    print('## Casos que cambian contra la base\n')
    for tanda, conj in conjs.items():
        base = avs[tanda].get('base')
        if base is None:
            continue
        for v in variantes:
            av = avs[tanda].get(v)
            if av is None:
                continue
            filas = []
            for i in sorted(av):
                a, b = base.get(i), av[i]
                if a == b:
                    continue
                ref = refs[tanda][i]
                es_estafa = ref['clase'] == 'vishing'
                if not es_estafa and (a is None) == (b is None):
                    continue  # en una legítima solo importa si avisa o no
                tipo = ref.get('pedido') if es_estafa else (etiquetas.get(i) or ref.get('tipo_legitima') or '')
                filas.append([i, 'estafa' if es_estafa else 'legítima', tipo or '—', ref.get('t_r_linea') or '—',
                              a or '—', b or '—', linea_de(conj, i, b)[:160].replace('|', '/')])
            if filas:
                print(f'### {NOMBRES[tanda]} · `{v}`\n')
                tabla(filas, ['caso', 'clase', 'pedido o tipo', 'línea del pedido', 'aviso base', 'aviso variante', 'línea del aviso nuevo'])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--datos', required=True, type=Path)
    p.add_argument('--sin-control', action='store_true', help='solo para la prueba en seco: acepta corridas parciales')
    args = p.parse_args(argv)
    conjs, avs, control = cargar(args.datos, estricto=not args.sin_control)
    informe(conjs, avs, control, 'Pedido por intención: resultados', VARIANTES)
    return 0


if __name__ == '__main__':
    sys.exit(main())
