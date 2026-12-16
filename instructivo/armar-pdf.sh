#!/bin/bash
# Convierte instructivo.html a PDF con Chrome. Correlo despues de editar el HTML.
cd "$(dirname "$0")"
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
[ -x "$CH" ] || CH="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
"$CH" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files \
  --virtual-time-budget=6000 \
  --print-to-pdf="$(pwd -W | sed 's|/|\\\\|g')\\Instructivo La Tercera.pdf" \
  "file:///$(pwd -W)/instructivo.html" 2>&1 | grep -i written
