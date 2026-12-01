#!/bin/sh
# Una pasada de E4B con el reconocedor de voz y el detector a la vez (unos 15 min). Desde esta carpeta, con el teléfono
# desbloqueado, la app en pantalla, desenchufado y en la misma Wi-Fi que la Mac (mirar la IP justo antes):
#
#   sh medir.sh asr-e4b-2 IP UDID BUNDLE   # segunda prueba: sin caché de prompts y con 8 checkpoints como máximo
#   sh medir.sh asr-e4b   IP UDID BUNDLE   # la primera, con las opciones por defecto de llama-server (ya corrida)
#
# En el teléfono, en Documents/: gemma-e4b.gguf, audio.wav y asr/. Deja ETIQUETA/ en esta carpeta; si falla por algo
# ajeno al modelo, se borra ETIQUETA/ y se corre de nuevo. Un quinto argumento cambia la carpeta de salida (lo usa
# prueba_en_seco.py).
set -eu
ETIQUETA=$1 IP=$2 UDID=$3 BUNDLE=$4
AQUI=$(cd "$(dirname "$0")" && pwd)
SALIDA=${5:-$AQUI}
case "$ETIQUETA" in
  asr-e4b) EXTRA="" ;;
  asr-e4b-2) EXTRA="--cache-ram 0 --ctx-checkpoints 8" ;;
  *) echo "asr-e4b-2 o asr-e4b"; exit 1 ;;
esac
python3 -I "$AQUI/../2026-11-21_iphone-15-pro-max-asr-y-detector/medir.py" "$ETIQUETA" --asr --consulta numero \
    --modelo-archivo gemma-e4b.gguf --modelo gemma4:e4b-it-q4_K_M \
    --ip "$IP" --dispositivo "$UDID" --bundle "$BUNDLE" --carpeta "$SALIDA" -- -ngl 99 $EXTRA
