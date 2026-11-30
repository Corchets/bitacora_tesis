#!/bin/sh
# La medición: una pasada de E4B con el reconocedor de voz y el detector a la vez (unos 15 min). Desde esta carpeta,
# con el teléfono desbloqueado, la app en pantalla, desenchufado y en la misma Wi-Fi que la Mac:
#
#   sh medir.sh IP UDID BUNDLE
#
# En el teléfono, en Documents/: gemma-e4b.gguf, audio.wav y asr/. Deja asr-e4b/ en esta carpeta; si falla, se borra
# asr-e4b/ y se corre de nuevo. Un cuarto argumento cambia la carpeta de salida (lo usa prueba_en_seco.py).
set -eu
IP=$1 UDID=$2 BUNDLE=$3
AQUI=$(cd "$(dirname "$0")" && pwd)
SALIDA=${4:-$AQUI}
python3 -I "$AQUI/../2026-11-21_iphone-15-pro-max-asr-y-detector/medir.py" asr-e4b --asr --consulta numero \
    --modelo-archivo gemma-e4b.gguf --modelo gemma4:e4b-it-q4_K_M \
    --ip "$IP" --dispositivo "$UDID" --bundle "$BUNDLE" --carpeta "$SALIDA" -- -ngl 99
