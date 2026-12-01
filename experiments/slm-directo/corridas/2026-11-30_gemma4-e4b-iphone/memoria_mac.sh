#!/bin/sh
# Memoria de llama-server con E4B en la Mac: levanta el servidor (con -lv 5, que anota checkpoints y caché de prompts),
# corre las seis conversaciones con la consulta del teléfono (solo el número) y anota el footprint del proceso cada
# segundo. Las salidas quedan en SALIDA/ETIQUETA, fuera del repo; memoria_mac.py las resume.
#
#   sh memoria_mac.sh LLAMA_SERVER GGUF SALIDA ETIQUETA [opciones extra de llama-server]
#   sh memoria_mac.sh .../llama-mac/bin/llama-server ~/modelos-iphone/gemma-e4b.gguf /tmp/mem defecto
#   sh memoria_mac.sh .../llama-mac/bin/llama-server ~/modelos-iphone/gemma-e4b.gguf /tmp/mem sin-cache-cp8 --cache-ram 0 --ctx-checkpoints 8
set -u
SERVIDOR=$1 GGUF=$2 SALIDA=$3 E=$4
shift 4
AQUI=$(cd "$(dirname "$0")" && pwd)
SLM=$AQUI/../..
D=$SALIDA/$E
rm -rf "$D" && mkdir -p "$D"
"$SERVIDOR" -m "$GGUF" --host 127.0.0.1 --port 18080 -c 4096 -np 1 --no-webui -ngl 99 -lv 5 "$@" > "$D/server.log" 2>&1 &
PID=$!
for i in $(seq 1 90); do curl -s -m 1 127.0.0.1:18080/health | grep -q ok && break; sleep 1; done
( while kill -0 $PID 2>/dev/null; do
    printf '%s %s\n' "$(date +%s)" "$(footprint -p $PID -f bytes 2>/dev/null | sed -n 's/.*Footprint: \([0-9]*\) B.*/\1/p')"
    sleep 1
  done ) > "$D/footprint.txt" &
MUESTRA=$!
(cd "$SLM" && python3 correr_android_latencia.py --conversaciones corridas/2026-11-11_a56-latencia-172/conversaciones-sub-6.json \
    --salida "$D/corrida" --prompt c-consejos-corte-riesgo --consulta numero --prefijo salto \
    --servidor "llama-server -m gemma-e4b.gguf -c 4096 -np 1 --no-webui -ngl 99 $* (Mac, Metal)" > "$D/ejecucion.log" 2>&1)
echo "$E: ejecutor=$?"
sleep 2
kill $PID; wait $PID 2>/dev/null; kill $MUESTRA 2>/dev/null
