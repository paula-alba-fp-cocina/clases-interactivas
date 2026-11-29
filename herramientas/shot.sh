#!/bin/sh
# uso: shot.sh ESCENA PASO salida.png
S="$(dirname "$0")"
timeout 40 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --user-data-dir="$S/chrome-prof" --window-size=1000,620 --virtual-time-budget=8000 \
  --screenshot="$3" "http://127.0.0.1:8765/index.html#s=$1,$2" 2>"$3.log" >/dev/null
echo "$1,$2 -> $? $(ls -la "$3" 2>/dev/null | awk '{print $5}')"
