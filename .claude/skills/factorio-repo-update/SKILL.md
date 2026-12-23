---
name: factorio-repo-update
description: Factorio-Repo josua/factorio aktualisieren – Server-Stand (Factorio-Version, Mods) von gameservertwo auslesen, Blaupausen-Bücher (nach Thema) neu erzeugen, im echten Factorio-Headless prüfen, committen und pushen. Nutzen bei "Factorio-Repo updaten", "Mods im Repo aktualisieren", "neue Blaupause ins Buch", "Bücher neu bauen".
---

# Factorio-Repo aktualisieren

Repo: https://gitlab.koenig.host/Josua/factorio (Branch `main`). **Jede Commit-Message geht als Nachricht in den Telegram-Kanal** – klare, aussagekräftige deutsche oder englische Messages schreiben (siehe README).

## Ablauf

1. Repo holen/aktualisieren: `git clone https://gitlab.koenig.host/Josua/factorio.git` bzw. `git pull`.
2. **Server-Stand** (Factorio-Version, Mods mit Version, Spielstände) → `SERVER.md`:
   `tools/server_stand.sh`
   (SSH `josua@gameservertwo.koenig.host -p 2222`, liest per `sudo -n` aus `/home/amp/.ampdata/instances/Factorio01/factorio/server`.)
3. **Bücher erzeugen**: `python3 tools/gen.py` → `Blueprints/Books/<NN-Thema>/buch.txt` (01-Zuege … 15-Aquilo), einzelne Blaupausen daneben und `Blueprints/Books/README.md`.
   - Inhalt der Bücher: `tools/books.py` (Listen START/MITTEL/LATE = Spielphase; `THEMES` verteilt jede Blaupause per Namensregel auf ein Themenbuch, neue Blaupause ohne passende Regel -> Fehler, dann Regel ergänzen). Bauformen (Schmelze, Bergbau, Bahnhof, Schiff …): `tools/designs.py`; Öl, Chemie, Montage-Reihen und Planeten-Wissenschaften: `tools/designs2.py`; Kreuzungen, Wartebereich, Durchgangs-/Flüssigkeitsbahnhof, Atomkraft, Verteidigung, Raketensilo, Schiffe, Planeten-Bausteine, 4-4-Balancer: `tools/designs3.py`. Vorhandene Repo-Blaupausen mit Test: `repo_bp(pfad, label, **sim)` (Beispiel `aquilo_starter`). Hilfen (Blueprint-Format, Schienen-Turtle, Fundament): `tools/bp.py`.
   - Vorhandene Blaupausen aus dem Repo lassen sich per Pfad in eine Buchliste in `books.py` aufnehmen.
4. **Prüfen** (Pflicht vor dem Push): `tools/check.sh`
   - Lädt beim ersten Mal Factorio-Headless in der Version aus `SERVER.md` nach `tools/.factorio` (kostenlos, enthält Space Age).
   - Baut jede Blaupause auf eigener Fläche/Plattform, belebt alle Geister und simuliert 150 s: Öfen schmelzen, Bohrer fördern, Dampfmaschinen laufen, ein Testzug fährt durch die Wendeschleife zum Bahnhof und wird be-/entladen, Plattformen produzieren (Weltraumwissenschaft, Treibstoff/Oxidator in den Triebwerken, Munition in den Türmen), Atomkraftwerk unter 450 MW Last, Verteidigungslinie gegen einen Beißer-Angriff.
   - Fahrende Züge: `b.variants = [(Name, dict(drives=[...]))]` – je Fahrt Einfahrt `x, y, h` (Gleisende, Fahrtrichtung 0–3 = N/O/S/W) und Ziel `ox, oy, oh` oder `station`. Der Test verlängert die Gleise nach außen, stellt die Züge drauf und prüft, dass alle am Ziel ankommen (mehrere Züge gleichzeitig = Signal-Test).
   - Jede Zeile muss `ERGEBNIS OK` zeigen. Bei `FEHLER` erst die Bauform reparieren.
   - Nach einem Factorio-Update auf dem Server: `tools/.factorio` löschen, damit die neue Version geladen wird.
5. Commit + Push auf `main`, z. B. `Update server mod list (Factorio 2.1.30)` oder `Add Vulcanus foundry blueprint to late book`.
6. Dem Nutzer den Link schicken: https://gitlab.koenig.host/Josua/factorio/-/tree/main/Blueprints/Books

## Wichtige Spielregeln (in 2.1 gemessen)

- Greifarm-Richtung = Seite, von der er nimmt. Band-Richtung = Fließrichtung. Bohrer-Richtung = Ausgabeseite.
- Schienen auf ungeraden Koordinaten; Haltestelle 2 Felder rechts vom Gleis (in Fahrtrichtung), Lok-Mitte 3 Felder hinter dem Halt, Waggons alle 7 Felder.
- 90°-Kurve = curved-rail-a, -b, -b, -a; Versatz 13/13 (siehe `_RIGHT` in `bp.py`). 45°: `half()` (Versatz 4/9), `diagonal(n)`, `unhalf()`; S-Kurve = half + diagonal + unhalf (mind. 8 seitlich).
- Signale: `Rail.signal()` setzt rechts vom Gleis am Gleisende. Jede Wartespur braucht an beiden Enden ein Signal, sonst ist sie ein Block mit der Einfahrt; Signale nicht direkt in eine Weiche setzen.
- Kesselwagen: Pumpe in der obersten Reihe des Waggons dockt nicht an (Reihen 2–6 gehen).
- Auf Raumplattformen gibt es keine Kisten; Greifarme nehmen nur aus dem Hub, nicht aus Frachtbuchten.
- Blitzsammler lassen sich nur auf der echten Fulgora-Oberfläche bauen (Test-Option `real_planet=True`).
- Weitere Test-Optionen (bpcheck): `insert=[[gebäude, item, n]]`, `boot_mw`/`boot_ticks` (Fremdstrom nur zum Anfahren), `preheat` (Wärmeteile vorheizen), `may_idle` (Rezepte, die untätig sein dürfen), `sinks` (Ausgänge leeren und zählen, Balancer-Test), `fusion=True` (Fusion auf Schiffen prüfen).
- Asteroidensammler: vordere Reihe und 3 Felder davor müssen leerer Weltraum sein. Triebwerke: hinter ihnen 90 Felder frei. `fill_tiles` beachtet das.
- Chemiewerk/Triebwerk-Anschlüsse: Treibstoff und Oxidator dürfen sich nirgends berühren (auch nicht über Nachbar-Triebwerke) – im Zweifel Unterflurrohr.

## Plattformen (2.1, gemessen 23.12.2026)
- Eine Plattform ist ein einziges Stromnetz, Strommasten sind nicht nötig (Repo-Schiffe haben keine).
- Asteroiden-Brocken und Promethium stapeln nur bis 1, der Hub hat 59 Plätze. Hub-Schiffe bekommen `_chunk_limit(b)` (designs.py): Konstante + Entscheider setzen die Sammler-Filter, höchstens ~10 je Sorte im Hub.
- Sammler-Filter in der Blaupause: `"chunk-filter": [{"index": 1, "name": "promethium-asteroid-chunk"}]`; per Schaltung: `control_behavior={"circuit_set_filters": True}`.
- Promethium-Lager: Schlangenband `_promethium_wing` (designs3.py).
- Repo-Schiffe testen: `repo_ship(..., insert=REPO_SHIP_FILL, fluid_in=[("heat-exchanger","water",200)], preheat=600, boot_mw=20)`; `slow_start` lässt die Triebwerke aus (Kaltstart dauert länger als der Test).
