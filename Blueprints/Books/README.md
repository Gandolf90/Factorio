# Blaupausen-Bücher

Automatisch erzeugt mit `tools/gen.py` und im echten Factorio (Headless, gleiche Version wie der Server) geprüft mit `tools/check.sh`.
**Alles auf einmal:** [`alle-buecher.txt`](alle-buecher.txt) enthält alle drei Bücher in einem Buch.

Import im Spiel: Inhalt von `buch.txt` kopieren -> Blaupausen-Bibliothek -> *Zeichenkette importieren*. Einzelne Blaupausen liegen daneben.

## Start – Frühes Spiel

Nauvis-Start: Schmelzen, Bergbau, Dampfstrom, erste Züge, erste Plattform.

Datei: [`Start/buch.txt`](Start/buch.txt)

- **Steinofen-Schmelze 24 (Eisen/Kupfer)** ([einzeln](Start/01-steinofen-schmelze-24-eisen-kupfer.txt)) – 24 Steinöfen. Mittleres Band: eine Spur Erz, eine Spur Kohle (fließt nach Norden). Platten kommen links und rechts oben raus. Für Kupfer einfach Kupfererz einspeisen.
- **Bergbaufeld 12 Bohrer** ([einzeln](Start/02-bergbaufeld-12-bohrer.txt)) – 12 elektrische Bohrer, Band in der Mitte (Ausgang oben). Kleine Strommasten. Untereinander setzbar.
- **Dampfkraftwerk 18 MW** ([einzeln](Start/03-dampfkraftwerk-18-mw.txt)) – Offshore-Pumpe links ans Wasser, 10 Kessel / 20 Dampfmaschinen. Kohle unten auf das Band (fließt nach Osten), Brenner-Greifarme füllen die Kessel.
- **Doppelgleis gerade 32** ([einzeln](Start/04-doppelgleis-gerade-32.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Doppelgleis Kurve 90°** ([einzeln](Start/05-doppelgleis-kurve-90.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs. Für Linkskurven die Blaupause spiegeln/drehen.
- **Ladebahnhof 1-2** ([einzeln](Start/06-ladebahnhof-1-2.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Band (links, fließt nach Norden) -> Kisten -> Waggons.
- **Entladebahnhof 1-2** ([einzeln](Start/07-entladebahnhof-1-2.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Waggons -> Kisten -> Band (links, fließt nach Süden).
- **Orbit-Wissenschaftsplattform** ([einzeln](Start/08-orbit-wissenschaftsplattform.txt)) – Erste Plattform, bleibt im Nauvis-Orbit. Am Hub ausrichten. Sammler -> Hub -> Brecher -> Ofen/Montage -> Weltraumwissenschaft im Hub. Munition wird selbst gefertigt (max. 20 im Hub).

## Mittel – Ausbau

Stahlöfen, größere Felder, 1-4-Züge, erstes Transportschiff.

Datei: [`Mittel/buch.txt`](Mittel/buch.txt)

- **Stahlofen-Schmelze 24 (Eisen/Kupfer)** ([einzeln](Mittel/01-stahlofen-schmelze-24-eisen-kupfer.txt)) – 24 Stahlöfen, schnelle Greifarme, Mittelmasten, rotes Band. Mittleres Band: eine Spur Erz (15/s = genau 24 Stahlöfen), eine Spur Kohle. Für mehr einfach nebeneinander setzen.
- **Stahl-Schmelze 24** ([einzeln](Mittel/02-stahl-schmelze-24.txt)) – Eisenplatten + Kohle auf das mittlere rote Band, Stahl kommt außen raus. Eine volle Spur Eisenplatten (15/s) reicht für 24 Stahlöfen.
- **Bergbaufeld 24 Bohrer** ([einzeln](Mittel/03-bergbaufeld-24-bohrer.txt)) – 24 elektrische Bohrer, Band in der Mitte (Ausgang oben), Mittelmasten.
- **Doppelgleis gerade 32** ([einzeln](Mittel/04-doppelgleis-gerade-32.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Doppelgleis Kurve 90°** ([einzeln](Mittel/05-doppelgleis-kurve-90.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Ladebahnhof 1-4** ([einzeln](Mittel/06-ladebahnhof-1-4.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Band (links, fließt nach Norden) -> Stahlkisten -> Waggons.
- **Entladebahnhof 1-4** ([einzeln](Mittel/07-entladebahnhof-1-4.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Waggons -> Stahlkisten -> Band (links, fließt nach Süden).
- **Transportschiff (innere Planeten)** ([einzeln](Mittel/08-transportschiff-innere-planeten.txt)) – Für Nauvis <-> Vulcanus / Gleba / Fulgora. Am Hub ausrichten. Treibstoff + Oxidator aus Asteroiden, Wasser aus Eis. Munition per Hub-Anforderung (Magazine/Panzerbrechende) – ein Filter-Greifarm legt sie auf das Turmband.

## Late – Spätes Spiel

Elektroöfen mit Beacons, große Bohrer, 2-8-Züge, Late-Schiffe (eigene + vorhandene aus dem Repo).

Datei: [`Late/buch.txt`](Late/buch.txt)

- **Elektroofen-Schmelze 24 mit Beacons** ([einzeln](Late/01-elektroofen-schmelze-24-mit-beacons.txt)) – 24 Elektroöfen mit Produktivitätsmodulen, Beacons mit Tempomodulen, Umspannwerke. Mittleres Band = Erz rein (fließt nach Osten), oberes/unteres Band = Platten raus.
- **Großbergbau 12 große Bohrer** ([einzeln](Late/02-grossbergbau-12-grosse-bohrer.txt)) – Große Bergbaubohrer (Vulcanus) beidseitig an einem Turbo-Band, Umspannwerke.
- **Doppelgleis gerade 32** ([einzeln](Late/03-doppelgleis-gerade-32.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Doppelgleis Kurve 90°** ([einzeln](Late/04-doppelgleis-kurve-90.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Ladebahnhof 2-8** ([einzeln](Late/05-ladebahnhof-2-8.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Für 2 Loks + 8 Waggons. Band -> Stahlkisten -> Massen-Greifarme -> Waggons.
- **Entladebahnhof 2-8** ([einzeln](Late/06-entladebahnhof-2-8.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Für 2 Loks + 8 Waggons. Waggons -> Kisten -> Band.
- **Late-Transporter mit Raketentürmen** ([einzeln](Late/07-late-transporter-mit-raketentuermen.txt)) – Wie das Transportschiff, zusätzlich drei Raketentürme vorne (für Fulgora/Aquilo-Routen mit großen Asteroiden). Raketen + Magazine per Hub-Anforderung.
- **Titan L** – übernommen aus [`Blueprints/Spaceships/LateGame/transport_planets_exept_aquilo.txt`](../../Blueprints/Spaceships/LateGame/transport_planets_exept_aquilo.txt)
- **Dune Messiah - No Stacking** – übernommen aus [`Blueprints/Spaceships/LateGame/aquilo_new.txt`](../../Blueprints/Spaceships/LateGame/aquilo_new.txt)
- **[planet=aquilo]Aquilo Ship[planet=aquilo]** – übernommen aus [`Blueprints/Spaceships/LateGame/aquilo_nuclear_v1.txt`](../../Blueprints/Spaceships/LateGame/aquilo_nuclear_v1.txt)
- **white science platform** – übernommen aus [`Blueprints/Spaceships/Specialized/white_science_platform.txt`](../../Blueprints/Spaceships/Specialized/white_science_platform.txt)
