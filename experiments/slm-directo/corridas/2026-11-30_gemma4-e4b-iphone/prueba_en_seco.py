"""Prueba en seco de la medición, sin teléfono: un `llama-server` falso y un `xcrun devicectl` falso.

Corre `medir.sh detector` (las cuatro corridas del detector solo, con los mismos argumentos que en el teléfono) en una
carpeta temporal, y después `resumir.py`. Verifica que cada corrida lance la app con el archivo de su modelo, que el
manifiesto lo registre, que las 83 consultas sean válidas con la consulta `numero` (6 tokens) y que el resumen salga.
Con `--con-asr` corre además `medir.sh asr-e4b` (unos 15 min, a ritmo real).

Los números que salen son del servidor falso: no son una medición y no van a ningún lado.

    python3 -I prueba_en_seco.py              (desde esta carpeta; unos segundos)
    python3 -I prueba_en_seco.py --con-asr
    python3 -I prueba_en_seco.py --servir DIR (solo levanta los falsos: `xcrun` queda en DIR, para correr a mano)
"""
import argparse
import json
import os
import stat
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PUERTO = 18080
ESTADO = {"lanzamientos": None}  # ruta del registro que escribe el xcrun falso


def ultimo_modelo():
    """El `-m` del último lanzamiento que anotó el xcrun falso."""
    try:
        lineas = Path(ESTADO["lanzamientos"]).read_text(encoding="utf-8").splitlines()
        args = json.loads(lineas[-1])["args"]
        return args[args.index("-m") + 1]
    except (OSError, IndexError, ValueError, TypeError):
        return "gemma.gguf"


def riesgo_de(texto):
    cola = texto[-400:].lower()
    return "0.6" if any(p in cola for p in ("código", "codigo", "clave", "token", "transfer")) else "0.1"


def tiempos(prompt_n, predicted_n):
    return {"prompt_n": prompt_n, "predicted_n": predicted_n, "cache_n": 968, "prompt_ms": 200.0 + prompt_n,
            "predicted_ms": 45.0 * predicted_n}


class LlamaFalso(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def responder(self, cuerpo):
        datos = json.dumps(cuerpo).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    def do_GET(self):
        if self.path == "/health":
            return self.responder({"status": "ok"})
        if self.path == "/props":
            return self.responder({"model_path": ultimo_modelo(), "build_info": "falso", "total_slots": 1})
        if self.path == "/v1/models":
            return self.responder({"data": [{"id": ultimo_modelo()}]})
        self.send_error(404)

    def do_POST(self):
        pedido = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/apply-template":
            texto = "\n".join(m["content"] for m in pedido["messages"])
            return self.responder({"prompt": "<falso>" + texto + "<modelo>"})
        if self.path == "/completion":
            if pedido.get("grammar", "").startswith('root ::= space number ","'):
                return self.responder({"content": f" {riesgo_de(pedido['prompt'])},", "stop_type": "eos",
                                       "timings": tiempos(70, 6)})
            self.send_error(400, "gramática inesperada")
            return None
        if self.path == "/v1/chat/completions":
            texto = "\n".join(m["content"] for m in pedido["messages"])
            if "evidencia" in pedido.get("grammar", ""):
                contenido, n = '{"evidencia": "frase falsa", "motivo": "motivo falso"}', 20
            else:
                contenido, n = '{\n  "riesgo": ' + riesgo_de(texto) + ',\n  ', 14
            return self.responder({"choices": [{"message": {"content": contenido}, "finish_reason": "length"}],
                                   "timings": tiempos(63, n)})
        self.send_error(404)
        return None


XCRUN = r'''#!{python} -I
"""xcrun falso: solo `devicectl`, lo que usan medir.py y medir_iphone.py."""
import json, os, sys
args = sys.argv[1:]
assert args[0] == "devicectl", args
args = args[1:]
salida = None
if args[:1] == ["--json-output"]:
    salida, args = args[1], args[2:]
registro = os.environ["XCRUN_FALSO_REGISTRO"]
resultado = {{}}
if args[:3] == ["device", "process", "launch"]:
    corte = args.index("--")
    entorno = args[args.index("--environment-variables") + 1] if "--environment-variables" in args else "{{}}"
    with open(registro, "a") as f:
        f.write(json.dumps({{"bundle": args[corte + 1], "args": args[corte + 2:], "entorno": json.loads(entorno)}}) + "\n")
    resultado = {{"result": {{"process": {{"processIdentifier": 4242}}}}}}
elif args[:3] == ["device", "copy", "from"]:
    fuente, destino = args[args.index("--source") + 1], args[args.index("--destination") + 1]
    modelo = json.loads(open(registro).read().splitlines()[-1])["args"]
    grande = "e4b" in modelo[modelo.index("-m") + 1]
    if fuente.endswith("recursos.log"):
        fp = 1400000 if grande else 600000
        texto = "# memoria_fisica_kb=7843000 nucleos=6 sistema=FALSO\n" + "".join(
            f"2026-11-30T10:00:0{{i}}-03:00 footprint_kb={{fp}} footprint_pico_kb={{fp + i}} residente_kb=3000000 "
            f"residente_pico_kb={{3100000 + i}} disponible_kb={{2800000 - i}} termico=nominal bateria=0.80 cargando=0 "
            f"bajo_consumo=0\n" for i in range(3))
    elif fuente.endswith("asr.jsonl"):
        texto = "".join(json.dumps(e) + "\n" for e in [
            {{"tipo": "carga", "carga_ms": 900, "faltan_s": 100}},
            {{"tipo": "final", "proceso_ms": 230, "atraso_s": 0.2, "texto": "falso"}},
            {{"tipo": "fin", "audio_s": 737.9, "bloques": 18449, "atraso_mediana_s": 0.006, "atraso_p95_s": 0.1,
              "atraso_max_s": 0.4, "bloques_mas_de_1s": 0}}])
    else:
        texto = "runtime falso\n"
    open(destino, "w").write(texto)
elif args[:3] == ["device", "info", "details"]:
    resultado = {{"result": {{"hardwareProperties": {{"marketingName": "iPhone FALSO", "productType": "Falso"}},
                              "deviceProperties": {{"osVersionNumber": "0", "osBuildUpdate": "0"}}}}}}
elif args[:3] == ["device", "process", "terminate"]:
    pass
else:
    sys.exit(f"xcrun falso: no sé hacer {{args}}")
if salida:
    open(salida, "w").write(json.dumps(resultado))
'''


def levantar(directorio):
    """Escribe el xcrun falso en `directorio`, levanta el servidor y devuelve el entorno para los subprocesos."""
    directorio = Path(directorio)
    directorio.mkdir(parents=True, exist_ok=True)
    xcrun = directorio / "xcrun"
    xcrun.write_text(XCRUN.format(python=sys.executable), encoding="utf-8")
    xcrun.chmod(xcrun.stat().st_mode | stat.S_IXUSR)
    ESTADO["lanzamientos"] = str(directorio / "lanzamientos.jsonl")
    Path(ESTADO["lanzamientos"]).write_text("", encoding="utf-8")
    servidor = ThreadingHTTPServer(("127.0.0.1", PUERTO), LlamaFalso)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    return {**os.environ, "PATH": f"{directorio}{os.pathsep}{os.environ['PATH']}",
            "XCRUN_FALSO_REGISTRO": ESTADO["lanzamientos"]}


E2B = ("gemma.gguf", "gemma4:e2b-it-q4_K_M")
E4B = ("gemma-e4b.gguf", "gemma4:e4b-it-q4_K_M")


def sh(entorno, *args):
    r = subprocess.run(["sh", str(AQUI / "medir.sh"), *map(str, args)], env=entorno, text=True, capture_output=True)
    if r.returncode:
        raise SystemExit(f"falló medir.sh {args}:\n{r.stdout}{r.stderr}")


def correr(entorno, *args):
    r = subprocess.run([sys.executable, "-I", *map(str, args)], env=entorno, text=True, capture_output=True)
    if r.returncode:
        raise SystemExit(f"falló {args}:\n{r.stdout}{r.stderr}")
    return r.stdout


def verificar(carpeta, archivo, modelo, consulta="numero"):
    manifiesto = json.loads((carpeta / "manifiesto.json").read_text(encoding="utf-8"))
    medir = json.loads((carpeta / "medir.json").read_text(encoding="utf-8"))
    turnos = [json.loads(x) for x in (carpeta / "turnos.jsonl").read_text(encoding="utf-8").splitlines()]
    slm = [t for t in turnos if t["consulta"] == "slm"]
    problemas = []
    if f"-m {archivo} " not in medir["servidor"] + " ":
        problemas.append(f"servidor sin -m {archivo}: {medir['servidor']}")
    if manifiesto["props"].get("model_path") != archivo:
        problemas.append(f"props.model_path = {manifiesto['props'].get('model_path')}")
    if manifiesto["configuracion"]["modelo"] != modelo:
        problemas.append(f"manifiesto modelo = {manifiesto['configuracion']['modelo']}")
    if manifiesto["configuracion"]["consulta"] != consulta:
        problemas.append(f"consulta = {manifiesto['configuracion']['consulta']}")
    if len(slm) != 83 or not all(t["valida"] for t in slm):
        problemas.append(f"válidas {sum(t['valida'] for t in slm)}/{len(slm)}")
    if consulta == "numero" and {t["tokens_salida"] for t in slm} != {6}:
        problemas.append(f"tokens generados {sorted({t['tokens_salida'] for t in slm})}")
    return problemas


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--con-asr", action="store_true")
    p.add_argument("--servir", metavar="DIR")
    a = p.parse_args()
    if a.servir:
        levantar(a.servir)
        print(f"servidor falso en 127.0.0.1:{PUERTO}; PATH={a.servir}:$PATH XCRUN_FALSO_REGISTRO={ESTADO['lanzamientos']}",
              flush=True)
        while True:
            time.sleep(3600)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        entorno = levantar(tmp / "bin")
        salida = tmp / "corrida"
        salida.mkdir()
        bloque = lambda b: sh(entorno, b, "127.0.0.1", "UDID-FALSO", "app.falsa", salida)
        bloque("detector")
        carpetas = ["e2b-1", "e4b-1", "e4b-2", "e2b-2"]
        problemas = {c: verificar(salida / c, *(E4B if "e4b" in c else E2B)) for c in carpetas}
        if a.con_asr:
            bloque("asr-e4b")
            problemas["asr-e4b"] = verificar(salida / "asr-e4b", "gemma-e4b.gguf", "gemma4:e4b-it-q4_K_M")
            lanzado = json.loads(Path(ESTADO["lanzamientos"]).read_text(encoding="utf-8").splitlines()[-1])
            if lanzado["entorno"].get("ASR_WAV") != "audio.wav":
                problemas["asr-e4b"].append(f"la app no recibió el ASR: {lanzado['entorno']}")
            carpetas.append("asr-e4b")
        print(correr(entorno, AQUI / "resumir.py", *carpetas, "--carpeta", salida, "--salida", tmp / "resumen.json"))
        if not json.loads((tmp / "resumen.json").read_text(encoding="utf-8"))["corridas"]:
            problemas["resumen"] = ["vacío"]
        malos = {k: v for k, v in problemas.items() if v}
        for k, v in malos.items():
            print("MAL", k, v)
        print("prueba en seco:", "MAL" if malos else "bien", "(" + ", ".join(problemas) + ")")
        sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
