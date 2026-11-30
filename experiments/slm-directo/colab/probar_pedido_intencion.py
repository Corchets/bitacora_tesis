#!/usr/bin/env python3
# Ejecutar en Google Colab desde COLAB-PEDIDO-INTENCION.ipynb: ver corridas/2026-11-30_pedido-intencion/README.md.
# Estado: propuesta sin discutir. Exploración posterior a la evaluación final. La configuración de la evaluación final
# (c-consejos-corte-riesgo) y dos variantes con un párrafo agregado (analizar.VARIANTES), como corrió la evaluación
# final: solo en las líneas de OTRA, cortando en el primer aviso.
#
# 1. Arma los conjuntos fuera del checkout, con conjuntos.py: desarrollo, el test reservado, las 33 coreanas y las
#    legítimas reales. Todo está en el repositorio: no hay que subir nada.
# 2. Instala zstd y Ollama con reintentos (colab/preparar_colab.py) y baja el modelo.
# 3. Humo de formato en los 3 casos de siempre (48 líneas), con los tres prompts. Si no pasa la base, no corre nada.
# 4. Corre prompt por prompt: desarrollo (alcance-140), test (vista principal), coreanas, legítimas reales y zona gris.
# 5. Imprime el análisis (corridas/2026-11-30_pedido-intencion/analizar.py) y baja todo como ZIP.
# Si se vuelve a ejecutar la celda en la misma sesión, lo que ya terminó no se repite.
# COLAB_REPO y COLAB_SALIDA solo existen para la prueba en seco.

import csv, hashlib, importlib.util, json, os, pathlib, shutil, subprocess, sys, time, urllib.request

REPO = pathlib.Path(os.environ.get('COLAB_REPO', '/content/bitacora_tesis'))
COMMIT = os.environ['COLAB_COMMIT']
head = subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', 'HEAD'], text=True).strip()
print('Commit:', head)
if head != COMMIT:
    raise RuntimeError(f'El checkout quedó en {head}, no en {COMMIT}; detener y revisar.')

SALIDA = pathlib.Path(os.environ.get('COLAB_SALIDA', '/content/resultados-pedido-intencion'))
SALIDA.mkdir(exist_ok=True)
try:
    gpu = subprocess.check_output(['nvidia-smi'], text=True)
except (OSError, subprocess.CalledProcessError) as error:
    raise RuntimeError('No hay GPU en esta sesión: elegí T4 en Entorno de ejecución → Cambiar tipo de entorno de ejecución '
                       'y volvé a ejecutar la celda.') from error
(SALIDA / 'gpu.txt').write_text(gpu, encoding='utf-8')
print(gpu)

exp = REPO / 'experiments/slm-directo'
os.chdir(exp)
sys.path.insert(0, str(exp))
import conjuntos  # noqa: E402
from detectores import PROMPTS_CORTE_RIESGO  # noqa: E402


def _modulo(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


ANALIZAR = exp / 'corridas/2026-11-30_pedido-intencion/analizar.py'
pi = _modulo('analizar_pedido_intencion', ANALIZAR)
prep = _modulo('preparar_colab', exp / 'colab/preparar_colab.py')
e3 = pi.e3
BASE, CARPETAS = pi.BASE, pi.PROMPTS  # carpeta → prompt
TODAS = list(CARPETAS.values())
if not set(TODAS) <= PROMPTS_CORTE_RIESGO:
    raise RuntimeError('Algún prompt no está cortado tras el riesgo (PROMPTS_CORTE_RIESGO); detener y revisar.')


def descargar(carpeta, nombre):
    return prep.descargar(carpeta, nombre, SALIDA.parent)


# 1. Conjuntos, fuera del checkout del tag (así correr.py no ve cambios sin commitear).
CONJ = SALIDA / 'conjuntos'
CONJ.mkdir(exist_ok=True)


def falta(nombre):
    """True si hay que armar el conjunto. Un armado que quedó a medias se borra, para rehacerlo."""
    if (CONJ / nombre / 'conjunto.json').exists():
        return False
    shutil.rmtree(CONJ / nombre, ignore_errors=True)
    return True


if falta('desarrollo'):
    conjuntos.preparar_desarrollo(CONJ)
if falta('test_reservado'):
    conjuntos.preparar_test(REPO, CONJ)
if falta('externo'):
    conjuntos.preparar_externo(exp / 'casos/externo/coreano', CONJ)
if falta('legitimas_reales'):
    conjuntos.preparar_legitimas_reales(exp / 'casos/externo/legitimas-reales', CONJ)
ORDEN = ['desarrollo', 'test_reservado', 'externo', 'legitimas_reales']
for nombre in ORDEN:
    print(conjuntos.resumen(conjuntos.Conjunto(CONJ / nombre)), flush=True)

# 2. Ollama: la misma versión, el mismo modelo y el mismo digest que la evaluación final.
OLLAMA_VERSION = e3.OLLAMA
print('zstd:', prep.asegurar_zstd(), flush=True)
prep.instalar_ollama(OLLAMA_VERSION)
os.environ['OLLAMA_HOST'] = '127.0.0.1:11434'
ollama_log = open(SALIDA.parent / 'ollama-colab.log', 'a')
ollama_proc = subprocess.Popen(['ollama', 'serve'], stdout=ollama_log, stderr=subprocess.STDOUT)
for _ in range(60):
    if subprocess.run(['ollama', 'list'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0:
        break
    time.sleep(2)
else:
    raise RuntimeError(f'Ollama no inició; revisar {SALIDA.parent / "ollama-colab.log"}')
version = subprocess.check_output(['ollama', '--version'], text=True)
print(version)
if OLLAMA_VERSION not in version:
    raise RuntimeError(f'Ollama quedó en otra versión ({version.strip()}); detener y revisar.')
MODEL = e3.MODELO
prep.reintentar(['ollama', 'pull', MODEL], 'La descarga del modelo')
with urllib.request.urlopen('http://127.0.0.1:11434/api/tags') as response:
    models = json.load(response)['models']
model = next(m for m in models if m['name'] == MODEL)
print('Digest:', model['digest'])
if model['digest'].removeprefix('sha256:') != e3.DIGEST:
    raise RuntimeError('Digest distinto al de la evaluación final; detener y revisar.')
(SALIDA / 'digest.txt').write_text(f"{MODEL} {model['digest']}\n", encoding='utf-8')

COMUNES = ['--modelos', MODEL, '--num-ctx', '4096', '--seed', '42', '--sin-reglas', '--hablantes', 'rol']
CORRIDA = ['--solo-otra']  # como la evaluación final: solo OTRA, y corta en el primer aviso
HUMO_CASOS = ['CV2-D-V-ORGANISMO_PREVISIONAL-004', 'CV2-D-L-BANCO-001', 'SC-WA-CODE-01-e01']
LINEAS_HUMO = 48


def correr(destino, etiqueta, *args):
    shutil.rmtree(destino, ignore_errors=True)  # una corrida cortada se repite entera
    destino.mkdir(parents=True)
    orden = [sys.executable, 'correr.py', *args, *COMUNES, '--etiqueta', etiqueta, '--salida', str(destino)]
    print('Ejecutando:', ' '.join(orden)[:600], flush=True)
    subprocess.run(orden, check=True)
    (run,) = [p for p in destino.iterdir() if (p / 'manifiesto.json').exists()]
    return run


# 3. Humo de formato, en todas las líneas de los 3 casos.
humo_dir = SALIDA / 'humo'
if (humo_dir / 'humo.json').exists():
    humo = json.loads((humo_dir / 'humo.json').read_text(encoding='utf-8'))
    print('Humo ya hecha en esta sesión:', {p: 'PASA' if d['pasa'] else 'NO PASA' for p, d in humo.items()}, flush=True)
else:
    run = correr(humo_dir / 'corrida', 'pedido-intencion-humo', '--conjunto', str(CONJ / 'desarrollo'), '--casos', ','.join(HUMO_CASOS),
                 '--prompts', ','.join(TODAS), '--seguir-tras-aviso')
    with open(run / 'actualizaciones.csv', encoding='utf-8-sig', newline='') as f:
        filas = [r for r in csv.DictReader(f) if r['detector'] == 'slm']
    humo = {}
    for prompt in TODAS:
        propias = [r for r in filas if r['prompt'] == prompt]
        leidas = sum(r['valida'] == 'true' for r in propias)
        humo[prompt] = {'lineas': len(propias), 'leidas': leidas,
                        'errores': sorted({r['error'] for r in propias if r['valida'] != 'true'}),
                        'pasa': len(propias) == leidas == LINEAS_HUMO}
    (humo_dir / 'humo.json').write_text(json.dumps(humo, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(humo, ensure_ascii=False, indent=2), flush=True)
if not humo[BASE]['pasa']:
    raise RuntimeError('La base no pasó la humo de formato: no se corre nada. Ver humo/humo.json.')
pasan = [p for p in TODAS if humo[p]['pasa']]

# 4. Las tandas, prompt por prompt: si Colab se corta, los primeros quedan completos.
for carpeta, prompt in CARPETAS.items():
    if prompt not in pasan:
        print(f'[{carpeta}] no corre: {prompt} no pasó la humo.', flush=True)
        continue
    for nombre in pi.TANDAS:
        conj_nombre, destino = pi.TANDAS[nombre][0], SALIDA / nombre / carpeta
        if (destino / 'TERMINADA.txt').exists():
            print(f'[{nombre}/{carpeta}] ya terminada en esta sesión; no se repite.', flush=True)
            continue
        ids = pi.casos_de(nombre, conjuntos.Conjunto(CONJ / conj_nombre))
        inicio = time.time()
        correr(destino, f'pedido-intencion-{nombre}-{carpeta}', '--conjunto', str(CONJ / conj_nombre), '--casos', ','.join(ids),
               '--prompts', prompt, *CORRIDA)
        (destino / 'TERMINADA.txt').write_text(
            f'{nombre} ({len(ids)} casos de {conj_nombre}) · {prompt} · {" ".join(CORRIDA)}\ncommit {COMMIT}\n'
            f'minutos {(time.time() - inicio) / 60:.1f}\n', encoding='utf-8')
        print(f'[{nombre}/{carpeta}] terminada en {(time.time() - inicio) / 60:.1f} min', flush=True)

# 5. Inventario, análisis y empaquetado.
subprocess.run([sys.executable, '-m', 'pip', 'freeze'], stdout=(SALIDA / 'pip-freeze.txt').open('w'), check=True)
(SALIDA / 'ollama-version.txt').write_text(version, encoding='utf-8')
(SALIDA / 'script-sha256.txt').write_text(
    hashlib.sha256((exp / 'colab/probar_pedido_intencion.py').read_bytes()).hexdigest() + '\n', encoding='utf-8')
(SALIDA / 'commit.txt').write_text(
    f'{COMMIT}\nPedido por intención: {", ".join(TODAS)} sobre {", ".join(pi.TANDAS)}, solo OTRA, corte en el primer aviso\n'
    + ''.join(f'{n} conjunto.json sha256 {conjuntos.sha256((CONJ / n / "conjunto.json").read_bytes())}\n' for n in ORDEN),
    encoding='utf-8')
try:
    analisis = subprocess.run([sys.executable, '-I', str(ANALIZAR), '--datos', str(SALIDA)], capture_output=True, text=True)
    (SALIDA / 'analisis-salida.md').write_text(analisis.stdout + analisis.stderr, encoding='utf-8')
    print(analisis.stdout[:6000], analisis.stderr[-2000:], flush=True)
except Exception as error:  # el análisis se puede repetir después, desde el ZIP
    print('No se pudo analizar en Colab:', repr(error), flush=True)
zip_local = descargar(SALIDA, 'resultados-pedido-intencion')
print('TERMINADO: todo está en', zip_local, flush=True)
