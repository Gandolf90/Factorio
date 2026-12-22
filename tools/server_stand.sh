#!/bin/bash
# Liest Factorio-Version, Mods und Spielstände vom Server gameservertwo und schreibt SERVER.md
set -e
cd "$(dirname "$0")/.."
HOST=${HOST:-josua@gameservertwo.koenig.host}
DIR=/home/amp/.ampdata/instances/Factorio01/factorio/server
ssh -p 2222 -o ConnectTimeout=15 "$HOST" "sudo -n bash -s" > /tmp/factorio-stand.$$ <<EOF
cd $DIR
echo "VERSION \$(grep -m1 -o 'Factorio [0-9.]* (build [0-9]*' factorio-current.log)"
grep -o 'Loading mod [^ ]* [0-9.]* (data.lua)' factorio-current.log | awk '{print "LOADED", \$3, \$4}'
cat mods/mod-list.json | tr -d ' \n' | grep -o '{"name":"[^"]*","enabled":[a-z]*}' | sed 's/{"name":"\([^"]*\)","enabled":\([a-z]*\)}/LIST \1 \2/'
for f in mods/*.zip; do echo "ZIP \$(basename \$f .zip)"; done
ls -t saves/ | grep -v '^_autosave' | head -3 | sed 's/^/SAVE /'
EOF
python3 - /tmp/factorio-stand.$$ <<'P'
import sys, datetime
lines = open(sys.argv[1]).read().splitlines()
ver = next(l[8:] for l in lines if l.startswith("VERSION")).replace("Factorio ", "")
loaded = {l.split()[1]: l.split()[2] for l in lines if l.startswith("LOADED")}
listed = [(l.split()[1], l.split()[2] == "true") for l in lines if l.startswith("LIST")]
zips = {}
for l in lines:
    if l.startswith("ZIP "):
        n, v = l[4:].rsplit("_", 1); zips[n] = v
saves = [l[5:] for l in lines if l.startswith("SAVE")]
dlc = {"base", "elevated-rails", "quality", "recycler", "space-age"}
out = [f"# Server-Stand Factorio01 (gameservertwo)", "",
       f"Stand: {datetime.date.today():%d.%m.%Y} – automatisch erzeugt mit `tools/server_stand.sh`.", "",
       f"- **Factorio:** {ver.replace('(build', '(Build')})" if "(build" in ver else f"- **Factorio:** {ver}",
       f"- **Spielstände:** {', '.join(saves)}", "",
       "## Mods", "", "| Mod | Version | Aktiv | Art |", "|---|---|---|---|"]
for n, en in listed:
    v = loaded.get(n) or zips.get(n) or "?"
    art = "Spiel / DLC" if n in dlc else "[Mod-Portal](https://mods.factorio.com/mod/%s)" % n
    out.append(f"| {n} | {v} | {'ja' if en else 'nein'} | {art} |")
out += ["", "Die Blaupausen-Bücher unter `Blueprints/Books/` nutzen nur Gebäude aus dem Grundspiel und Space Age – sie funktionieren mit und ohne diese Mods.", ""]
open("SERVER.md", "w").write("\n".join(out))
print("\n".join(out))
P
rm -f /tmp/factorio-stand.$$
