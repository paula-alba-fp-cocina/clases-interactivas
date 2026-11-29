#!/bin/bash
# Genera los MP3 de una página a partir de su guiones.txt con la voz del proyecto.
# Uso (desde la carpeta del proyecto): bash herramientas/generar-audios.sh clases/masas-batidas-laboratorio [velocidad]
set -e
DIR="$1"
VENV=~/voz-clases/venv/bin
VOZ=~/voz-clases/voces/es_AR-daniela-high.onnx
VELOCIDAD="${2:-1.22}"   # 1.22 = velocidad elegida por Paula (más alto = más lento)
TMP=$(mktemp -d)
mkdir -p "$DIR/audio"
grep -v '^#' "$DIR/guiones.txt" | grep '|' | while IFS='|' read -r id texto; do
  echo "$texto" | "$VENV/piper" -m "$VOZ" --length-scale "$VELOCIDAD" -f "$TMP/$id.wav" 2>/dev/null
  "$VENV/ffmpeg" -y -loglevel error -i "$TMP/$id.wav" -codec:a libmp3lame -qscale:a 4 "$DIR/audio/$id.mp3"
  echo "✓ $id"
done
rm -rf "$TMP"
