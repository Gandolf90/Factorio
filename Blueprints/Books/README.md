# Blaupausen-Bücher

Automatisch erzeugt mit `tools/gen.py` und im echten Factorio (Headless, gleiche Version wie der Server) geprüft mit `tools/check.sh`.
**Alles auf einmal:** [`alle-buecher.txt`](alle-buecher.txt) enthält alle drei Bücher in einem Buch.

Import im Spiel: Inhalt von `buch.txt` kopieren -> Blaupausen-Bibliothek -> *Zeichenkette importieren*. Einzelne Blaupausen liegen daneben.

## Start – Frühes Spiel

Nauvis-Start: Schmelzen, Bergbau, Dampfstrom, rote/grüne Wissenschaft, erste Züge, erste Plattform.

Datei: [`Start/buch.txt`](Start/buch.txt)

- **Steinofen-Schmelze 24 (Eisen/Kupfer)** ([einzeln](Start/01-steinofen-schmelze-24-eisen-kupfer.txt)) – 24 Steinöfen. Mittleres Band: eine Spur Erz, eine Spur Kohle (fließt nach Norden). Platten kommen links und rechts oben raus. Für Kupfer einfach Kupfererz einspeisen.
- **Bergbaufeld 12 Bohrer** ([einzeln](Start/02-bergbaufeld-12-bohrer.txt)) – 12 elektrische Bohrer, Band in der Mitte (Ausgang oben). Kleine Strommasten. Untereinander setzbar.
- **Dampfkraftwerk 18 MW** ([einzeln](Start/03-dampfkraftwerk-18-mw.txt)) – Offshore-Pumpe links ans Wasser, 10 Kessel / 20 Dampfmaschinen. Kohle unten auf das Band (fließt nach Osten), Brenner-Greifarme füllen die Kessel.
- **Doppelgleis gerade 32** ([einzeln](Start/04-doppelgleis-gerade-32.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Doppelgleis Kurve 90°** ([einzeln](Start/05-doppelgleis-kurve-90.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs. Für Linkskurven die Blaupause spiegeln/drehen.
- **Ladebahnhof 1-2** ([einzeln](Start/06-ladebahnhof-1-2.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Band (links, fließt nach Norden) -> Kisten -> Waggons.
- **Entladebahnhof 1-2** ([einzeln](Start/07-entladebahnhof-1-2.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Waggons -> Kisten -> Band (links, fließt nach Süden).
- **Rote Wissenschaft (10 Montagen)** ([einzeln](Start/08-rote-wissenschaft-10-montagen.txt)) – Band oben: Eisen + Kupfer (fließt nach Osten). Erste Montage macht Zahnräder aufs zweite Band. Wissenschaft kommt unten raus (1,5/s).
- **Grüne Wissenschaft (12 Montagen)** ([einzeln](Start/09-gruene-wissenschaft-12-montagen.txt)) – Komplett: Band oben Eisen + grüne Schaltkreise. Oben werden Zahnräder, Bänder und Greifarme gebaut, unten 12 Montagen grüne Wissenschaft (1,5/s), Ausgabe ganz unten.
- **Grüne Schaltkreise (6 Kabel : 4 Schaltkreise)** ([einzeln](Start/10-gruene-schaltkreise-6-kabel-4-schaltkreise.txt)) – Kupfer aufs obere Band, Eisen auf das Band in der Mitte (2. von unten). Verhältnis 3:2, Schaltkreise ganz unten raus (6/s).
- **Orbit-Wissenschaftsplattform** ([einzeln](Start/11-orbit-wissenschaftsplattform.txt)) – Erste Plattform, bleibt im Nauvis-Orbit. Am Hub ausrichten. Sammler -> Hub -> Brecher -> Ofen/Montage -> Weltraumwissenschaft im Hub. Munition wird selbst gefertigt (max. 20 im Hub).

## Mittel – Ausbau

Stahlöfen, Öl und Chemie, Militär- und blaue Wissenschaft, größere Felder, 1-4-Züge, erstes Transportschiff.

Datei: [`Mittel/buch.txt`](Mittel/buch.txt)

- **Stahlofen-Schmelze 24 (Eisen/Kupfer)** ([einzeln](Mittel/01-stahlofen-schmelze-24-eisen-kupfer.txt)) – 24 Stahlöfen, schnelle Greifarme, Mittelmasten, rotes Band. Mittleres Band: eine Spur Erz (15/s = genau 24 Stahlöfen), eine Spur Kohle. Für mehr einfach nebeneinander setzen.
- **Stahl-Schmelze 24** ([einzeln](Mittel/02-stahl-schmelze-24.txt)) – Eisenplatten + Kohle auf das mittlere rote Band, Stahl kommt außen raus. Eine volle Spur Eisenplatten (15/s) reicht für 24 Stahlöfen.
- **Bergbaufeld 24 Bohrer** ([einzeln](Mittel/03-bergbaufeld-24-bohrer.txt)) – 24 elektrische Bohrer, Band in der Mitte (Ausgang oben), Mittelmasten.
- **Solarfeld 18x18 (24 Panels / 26 Akkus)** ([einzeln](Mittel/04-solarfeld-18x18-24-panels-26-akkus.txt)) – Ca. 1,0 MW Tag-und-Nacht-Leistung auf Nauvis (Spitze 1,44 MW). Umspannwerk in der Mitte; Blöcke lückenlos nebeneinander setzen, sie verbinden sich selbst. An ein bestehendes Netz: ein Mast/Umspannwerk in Reichweite (18 Felder).
- **Doppelgleis gerade 32** ([einzeln](Mittel/05-doppelgleis-gerade-32.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Doppelgleis Kurve 90°** ([einzeln](Mittel/06-doppelgleis-kurve-90.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Ladebahnhof 1-4** ([einzeln](Mittel/07-ladebahnhof-1-4.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Band (links, fließt nach Norden) -> Stahlkisten -> Waggons.
- **Entladebahnhof 1-4** ([einzeln](Mittel/08-entladebahnhof-1-4.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Waggons -> Stahlkisten -> Band (links, fließt nach Süden).
- **Ölraffinerie 5 (fortgeschritten)** ([einzeln](Mittel/09-oelraffinerie-5-fortgeschritten.txt)) – 5 Raffinerien. Unten links rein: Wasser (obere Leitung) und Rohöl (untere). Oben rechts raus: Schweröl, Leichtöl, Petroleum (von unten nach oben).
- **Cracken Schweröl -> Leichtöl** ([einzeln](Mittel/10-cracken-schweroel-leichtoel.txt)) – Links rein: Wasser (untere Leitung), Schweröl (obere). Leichtöl kommt unten raus.
- **Cracken Leichtöl -> Petroleum** ([einzeln](Mittel/11-cracken-leichtoel-petroleum.txt)) – Links rein: Wasser (untere Leitung), Leichtöl (obere). Petroleum kommt unten raus.
- **Kunststoff (8 Chemiewerke)** ([einzeln](Mittel/12-kunststoff-8-chemiewerke.txt)) – Petroleum oben links rein, Kohle auf das unterste Band, Kunststoff aufs Band darüber.
- **Schwefel (4 Chemiewerke)** ([einzeln](Mittel/13-schwefel-4-chemiewerke.txt)) – Links rein: Wasser (untere Leitung), Petroleum (obere). Schwefel kommt unten aufs Band.
- **Schwefelsäure (3 Chemiewerke)** ([einzeln](Mittel/14-schwefelsaeure-3-chemiewerke.txt)) – Band oben: Eisen + Schwefel, Wasserleitung darunter. Säure kommt unten raus.
- **Schmiermittel (2 Chemiewerke)** ([einzeln](Mittel/15-schmiermittel-2-chemiewerke.txt)) – Schweröl oben links rein, Schmiermittel unten raus.
- **Rote Schaltkreise (2 Kabel : 10 Schaltkreise)** ([einzeln](Mittel/16-rote-schaltkreise-2-kabel-10-schaltkreise.txt)) – Kupfer aufs obere Band, Kunststoff auf die linke Spur des 3. Bandes (Kabel kommen auf die rechte), grüne Schaltkreise aufs 4. Band. Rote Schaltkreise ganz unten.
- **Motoren (10 Montagen)** ([einzeln](Mittel/17-motoren-10-montagen.txt)) – Eisen aufs obere Band, Stahl auf die linke Spur des 3. Bandes. Zahnräder/Rohre werden selbst gebaut. Motoren ganz unten.
- **Militär-Wissenschaft (schwarz, 8 Montagen)** ([einzeln](Mittel/18-militaer-wissenschaft-schwarz-8-montagen.txt)) – Band 1: panzerbrechende Munition + Granaten, Band 2: Mauern. Wissenschaft unten.
- **Blaue Wissenschaft (12 Montagen)** ([einzeln](Mittel/19-blaue-wissenschaft-12-montagen.txt)) – Band 1: rote Schaltkreise + Motoren, Band 2: Schwefel. Wissenschaft unten.
- **Transportschiff (innere Planeten)** ([einzeln](Mittel/20-transportschiff-innere-planeten.txt)) – Für Nauvis <-> Vulcanus / Gleba / Fulgora. Am Hub ausrichten. Treibstoff + Oxidator aus Asteroiden, Wasser aus Eis. Munition per Hub-Anforderung (Magazine/Panzerbrechende) – ein Filter-Greifarm legt sie auf das Turmband.

## Late – Spätes Spiel

Elektroöfen mit Beacons, lila/gelbe Wissenschaft, Planeten-Wissenschaften, große Bohrer, 2-8-Züge, Late-Schiffe (eigene + vorhandene aus dem Repo).

Datei: [`Late/buch.txt`](Late/buch.txt)

- **Elektroofen-Schmelze 24 mit Beacons** ([einzeln](Late/01-elektroofen-schmelze-24-mit-beacons.txt)) – 24 Elektroöfen mit Produktivitätsmodulen, Beacons mit Tempomodulen, Umspannwerke. Mittleres Band = Erz rein (fließt nach Osten), oberes/unteres Band = Platten raus.
- **Großbergbau 12 große Bohrer** ([einzeln](Late/02-grossbergbau-12-grosse-bohrer.txt)) – Große Bergbaubohrer (Vulcanus) beidseitig an einem Turbo-Band, Umspannwerke.
- **Doppelgleis gerade 32** ([einzeln](Late/03-doppelgleis-gerade-32.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Doppelgleis Kurve 90°** ([einzeln](Late/04-doppelgleis-kurve-90.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Ladebahnhof 2-8** ([einzeln](Late/05-ladebahnhof-2-8.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Für 2 Loks + 8 Waggons. Band -> Stahlkisten -> Massen-Greifarme -> Waggons.
- **Entladebahnhof 2-8** ([einzeln](Late/06-entladebahnhof-2-8.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Für 2 Loks + 8 Waggons. Waggons -> Kisten -> Band.
- **Lila Wissenschaft (12 Montagen)** ([einzeln](Late/07-lila-wissenschaft-12-montagen.txt)) – Band 1: Schienen + Elektroöfen, Band 2: Produktivitätsmodule. Wissenschaft unten.
- **Gelbe Wissenschaft (12 Montagen)** ([einzeln](Late/08-gelbe-wissenschaft-12-montagen.txt)) – Band 1: Prozessoren + Roboterrahmen, Band 2: Leichtbauteile. Wissenschaft unten.
- **Prozessoren (blaue Schaltkreise, 8)** ([einzeln](Late/09-prozessoren-blaue-schaltkreise-8.txt)) – Unteres Band oben: grüne + rote Schaltkreise, Schwefelsäure in das Rohr unten links. Prozessoren aufs oberste Band.
- **Elektromotoren (8)** ([einzeln](Late/10-elektromotoren-8.txt)) – Unteres Band oben: grüne Schaltkreise + Motoren, Schmiermittel ins Rohr unten. Elektromotoren aufs oberste Band.
- **Leichtbauteile (10 Montagen)** ([einzeln](Late/11-leichtbauteile-10-montagen.txt)) – Band 1: Kupfer + Stahl, Band 2: Kunststoff.
- **Roboterrahmen (8 Montagen)** ([einzeln](Late/12-roboterrahmen-8-montagen.txt)) – Band 1: Elektromotoren + Batterien, Band 2: Stahl + grüne Schaltkreise.
- **Batterien (6 Chemiewerke)** ([einzeln](Late/13-batterien-6-chemiewerke.txt)) – Schwefelsäure oben links, Eisen + Kupfer aufs unterste Band, Batterien darüber.
- **Vulcanus: Lava -> geschmolzenes Eisen (4 Gießereien)** ([einzeln](Late/14-vulcanus-lava-geschmolzenes-eisen-4-giessereien.txt)) – Lava ins Rohr unten links (Offshore-Pumpe am Lavasee), Kalzit aufs Band (rechte Spur). Geschmolzenes Eisen oben links raus, Stein kommt aufs Band.
- **Vulcanus: Lava -> geschmolzenes Kupfer (4 Gießereien)** ([einzeln](Late/15-vulcanus-lava-geschmolzenes-kupfer-4-giessereien.txt)) – Wie Eisen, nur Kupfer.
- **Vulcanus: Wolframplatten (4 Gießereien)** ([einzeln](Late/16-vulcanus-wolframplatten-4-giessereien.txt)) – Wolframerz aufs untere Band, geschmolzenes Eisen ins Rohr unten. Platten aufs obere Band.
- **Vulcanus: Wolframkarbid (6)** ([einzeln](Late/17-vulcanus-wolframkarbid-6.txt)) – Kohlenstoff + Wolframerz aufs untere Band, Schwefelsäure ins Rohr. Karbid aufs obere Band.
- **Vulcanus: Metallurgie-Wissenschaft (4 Gießereien)** ([einzeln](Late/18-vulcanus-metallurgie-wissenschaft-4-giessereien.txt)) – Wolframkarbid + Wolframplatten aufs untere Band, geschmolzenes Kupfer ins Rohr unten. Wissenschaft aufs obere Band.
- **Fulgora: Holmiumlösung (2 Chemiewerke)** ([einzeln](Late/19-fulgora-holmiumloesung-2-chemiewerke.txt)) – Band: Stein + Holmiumerz, Wasser oben. Lösung unten raus.
- **Fulgora: Elektromagnetische Wissenschaft (4)** ([einzeln](Late/20-fulgora-elektromagnetische-wissenschaft-4.txt)) – Band oben: Superkondensatoren + Akkus. Holmiumlösung in die obere Leitung, Elektrolyt in die untere. Wissenschaft unten.
- **Gleba: Bioflux (8 Biokammern)** ([einzeln](Late/21-gleba-bioflux-8-biokammern.txt)) – Band 1: Yumako-Brei + Gelee, Band 2: Nährstoffe (Brennstoff der Biokammern). Bioflux unten.
- **Gleba: Nährstoffe aus Bioflux (4 Biokammern)** ([einzeln](Late/22-gleba-naehrstoffe-aus-bioflux-4-biokammern.txt)) – Band 1: Bioflux, Band 2: etwas Nährstoffe zum Anfahren. Nährstoffe unten.
- **Gleba: Agrarwissenschaft (8 Biokammern)** ([einzeln](Late/23-gleba-agrarwissenschaft-8-biokammern.txt)) – Band 1: Bioflux + Pentapoden-Eier, Band 2: Nährstoffe. Wissenschaft unten – verdirbt, schnell abtransportieren.
- **Aquilo: Kryo-Wissenschaft (3)** ([einzeln](Late/24-aquilo-kryo-wissenschaft-3.txt)) – Band unten: Eis + Lithiumplatten. Kaltes Fluorketon ins Rohr unten links, heißes Fluorketon kommt oben rechts raus (zum Kühlen zurückführen). Wissenschaft aufs obere Band.
- **Late-Transporter mit Raketentürmen** ([einzeln](Late/25-late-transporter-mit-raketentuermen.txt)) – Wie das Transportschiff, zusätzlich drei Raketentürme vorne (für Fulgora/Aquilo-Routen mit großen Asteroiden). Raketen + Magazine per Hub-Anforderung.
- **Titan L** – übernommen aus [`Blueprints/Spaceships/LateGame/transport_planets_exept_aquilo.txt`](../../Blueprints/Spaceships/LateGame/transport_planets_exept_aquilo.txt)
- **Dune Messiah - No Stacking** – übernommen aus [`Blueprints/Spaceships/LateGame/aquilo_new.txt`](../../Blueprints/Spaceships/LateGame/aquilo_new.txt)
- **[planet=aquilo]Aquilo Ship[planet=aquilo]** – übernommen aus [`Blueprints/Spaceships/LateGame/aquilo_nuclear_v1.txt`](../../Blueprints/Spaceships/LateGame/aquilo_nuclear_v1.txt)
- **white science platform** – übernommen aus [`Blueprints/Spaceships/Specialized/white_science_platform.txt`](../../Blueprints/Spaceships/Specialized/white_science_platform.txt)
