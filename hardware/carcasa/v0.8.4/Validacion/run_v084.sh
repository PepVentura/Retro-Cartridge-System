#!/usr/bin/env bash
cd "$(dirname "$0")"
mkdir -p tmp
try(){ k="$1";z="$2"; QT_QPA_PLATFORM=offscreen openscad --export-format binstl -D 'pieza="check"' -D "caso=\"$k\"" -D "cota=$z" -o "tmp/${k}_${z}.stl" pruebas_v084.scad > "tmp/${k}_${z}.log" 2>&1 || true; }
for k in techo cables_nominales; do try "$k" 72 & done
wait
for z in 76 75.5 75 74.75 74.5 74 73 72 69 65 58; do
  for k in correcta invertida; do
    (try "$k" "$z") &
    if (( $(jobs -rp|wc -l) >= 4 ));then wait -n;fi
  done
done
wait
