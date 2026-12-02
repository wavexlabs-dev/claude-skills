#!/usr/bin/env bash
set -euo pipefail
export PYTHONUTF8=1 V=V10
cd "C:/Users/Pablo/Documents/Produccion/muse y yo ep 4/_edicion"
python final.py bloques
rm -f final/mod_M*.mp4 final/mod_M*.wav final/base_* final/voz_M*
python final.py modulos
python mapa_voz.py aplicar v3_mapa.json adobe_podcast/EP4_voz_V2_enhanced.wav final/voz_total.wav adobe_podcast/EP4_voz_V10_enhanced.wav
VOZ="C:/Users/Pablo/Documents/Produccion/muse y yo ep 4/_edicion/adobe_podcast/EP4_voz_V10_enhanced.wav" python final.py audio
python final.py master
echo FIN
