#!/bin/bash
# Prüft alle Blaupausen in einem lokalen Factorio-Headless (Pfad in $FACTORIO, Standard ./.factorio)
set -e
cd "$(dirname "$0")"
F=${FACTORIO:-$PWD/.factorio}
python3 gen.py --test bpcheck >/dev/null
rm -rf "$F/mods/bpcheck"; mkdir -p "$F/mods"; cp -r bpcheck "$F/mods/bpcheck"
cat > "$F/mods/mod-list.json" <<'J'
{"mods":[{"name":"base","enabled":true},{"name":"elevated-rails","enabled":true},{"name":"quality","enabled":true},{"name":"recycler","enabled":true},{"name":"space-age","enabled":true},{"name":"bpcheck","enabled":true}]}
J
B="$F/factorio/bin/x64/factorio"
if [ ! -x "$B" ]; then  # Headless-Server (kostenlos, enthält Space Age) einmalig laden
  V=${FACTORIO_VERSION:-$(grep -o '[0-9]\+\.[0-9]\+\.[0-9]\+' ../SERVER.md | head -1)}
  echo "Lade Factorio-Headless $V ..."
  curl -sL "https://factorio.com/get-download/$V/headless/linux64" | tar -xJ -C "$F"
fi
[ -f "$F/map.zip" ] || { mv "$F/mods/bpcheck" "$F/bpcheck.off"; "$B" --mod-directory "$F/mods" --create "$F/map.zip" >/dev/null; mv "$F/bpcheck.off" "$F/mods/bpcheck"; }
"$B" --mod-directory "$F/mods" --benchmark "$F/map.zip" --benchmark-ticks 9001 2>&1 | grep -E "BPCHECK|Error|control.lua" | sed 's/^BPCHECK\t//'
