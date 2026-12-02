#!/usr/bin/env bash
# Copia de revisión para la Sala de Revisión: 720x1280, ~1.7 Mbps, menor a 20 MiB por minuto de video.
# Uso: bash proxy_revision.sh entrada.mp4 salida.mp4
set -euo pipefail
in="$1"; out="$2"
ffmpeg -y -loglevel error -i "$in" -vf scale=720:1280 -c:v libx264 -preset slow -b:v 1700k -maxrate 2200k -bufsize 4400k \
  -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$out"
bytes=$(stat -f%z "$out" 2>/dev/null || stat -c%s "$out")
echo "$out · $((bytes/1048576)) MiB"
[ "$bytes" -lt 20971520 ] || echo "AVISO: pasa de 20 MiB; baja -b:v (p. ej. 1200k) y vuelve a correrlo."
