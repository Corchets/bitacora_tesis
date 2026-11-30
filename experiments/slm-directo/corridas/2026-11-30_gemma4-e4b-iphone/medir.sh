#!/bin/sh
# Los bloques de la medición, en el orden del README. Desde esta carpeta, con el teléfono desbloqueado, la app en
# pantalla, desenchufado y en la misma Wi-Fi que la Mac:
#
#   sh medir.sh detector IP UDID BUNDLE   # e2b-1, e4b-1, e4b-2, e2b-2, seguidas (unos 10 min)
#   sh medir.sh asr-e4b  IP UDID BUNDLE   # ASR + detector con E4B (unos 15 min)
#   sh medir.sh asr-e2b  IP UDID BUNDLE   # ASR + detector con E2B (unos 15 min)
#
# En el teléfono, en Documents/: gemma.gguf (E2B) y gemma-e4b.gguf (E4B); para los bloques con ASR, además audio.wav
# y asr/. Si una corrida falla, el resto del bloque no corre: se repite a mano la que falta, con el comando que se ve
# abajo (la carpeta de la que falló hay que borrarla antes). Un quinto argumento cambia la carpeta de salida (lo usa
# prueba_en_seco.py).
set -eu
BLOQUE=$1 IP=$2 UDID=$3 BUNDLE=$4
AQUI=$(cd "$(dirname "$0")" && pwd)
SALIDA=${5:-$AQUI}
E4B="--modelo-archivo gemma-e4b.gguf --modelo gemma4:e4b-it-q4_K_M"
COMUNES="--ip $IP --dispositivo $UDID --bundle $BUNDLE --carpeta $SALIDA"
DETECTOR="$AQUI/../2026-11-21_solo-el-numero/medir_iphone.py"
ASR="$AQUI/../2026-11-21_iphone-15-pro-max-asr-y-detector/medir.py"
case "$BLOQUE" in
  detector)
    python3 -I "$DETECTOR" e2b-1 --consulta numero $COMUNES
    python3 -I "$DETECTOR" e4b-1 --consulta numero $E4B $COMUNES
    python3 -I "$DETECTOR" e4b-2 --consulta numero $E4B $COMUNES
    python3 -I "$DETECTOR" e2b-2 --consulta numero $COMUNES ;;
  asr-e4b) python3 -I "$ASR" asr-e4b --asr --consulta numero $E4B $COMUNES -- -ngl 99 ;;
  asr-e2b) python3 -I "$ASR" asr-e2b --asr --consulta numero $COMUNES -- -ngl 99 ;;
  *) echo "detector, asr-e4b o asr-e2b"; exit 1 ;;
esac
