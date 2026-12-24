# Blaupausen-Bücher

Automatisch erzeugt mit `tools/gen.py` und im echten Factorio (Headless, gleiche Version wie der Server) geprüft mit `tools/check.sh`.
**Alles auf einmal:** [`alle-buecher.txt`](alle-buecher.txt) enthält alle Bücher in einem Buch.

Import im Spiel: Inhalt von `buch.txt` kopieren -> Blaupausen-Bibliothek -> *Zeichenkette importieren*. Einzelne Blaupausen liegen daneben.

## Züge

Doppelgleis, Kurve, Kreuzungen, Wartebereich, End- und Durchgangsbahnhöfe 1-2 / 1-4 / 2-8, Flüssigkeitsbahnhöfe.

Datei: [`01-Zuege/buch.txt`](01-Zuege/buch.txt)

- **Doppelgleis gerade 32** ([einzeln](01-Zuege/01-doppelgleis-gerade-32.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Doppelgleis Kurve 90°** ([einzeln](01-Zuege/02-doppelgleis-kurve-90.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs. Für Linkskurven die Blaupause spiegeln/drehen.
- **Ladebahnhof 1-2** ([einzeln](01-Zuege/03-ladebahnhof-1-2.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Band (links, fließt nach Norden) -> Kisten -> Waggons.
- **Entladebahnhof 1-2** ([einzeln](01-Zuege/04-entladebahnhof-1-2.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Waggons -> Kisten -> Band (links, fließt nach Süden).
- **Kreuzung 4-Wege** ([einzeln](01-Zuege/05-kreuzung-4-wege.txt)) – Für das Doppelgleis dieses Buchs (Rechtsverkehr, Abstand 4). Kettensignale an den Einfahrten, Signale an den Ausfahrten: Züge fahren nur in die Kreuzung, wenn sie sie auch wieder verlassen können. Alle Fahrtrichtungen inkl. Links- und Rechtsabbieger.
- **T-Kreuzung** ([einzeln](01-Zuege/06-t-kreuzung.txt)) – Für das Doppelgleis dieses Buchs (Rechtsverkehr, Abstand 4). Kettensignale an den Einfahrten, Signale an den Ausfahrten: Züge fahren nur in die Kreuzung, wenn sie sie auch wieder verlassen können. Durchgehende Strecke Nord-Süd, Abzweig nach Osten in beide Richtungen. Für Westen drehen/spiegeln.
- **Abzweig rechts** ([einzeln](01-Zuege/07-abzweig-rechts.txt)) – Für das Doppelgleis dieses Buchs (Rechtsverkehr, Abstand 4). Kettensignale an den Einfahrten, Signale an den Ausfahrten: Züge fahren nur in die Kreuzung, wenn sie sie auch wieder verlassen können. Nur Rechtsabbieger (von Süden nach Osten, von Osten nach Norden) – ohne Kreuzungen, für Bahnhofsanbindungen.
- **Wartebereich 4 Züge (Stacker)** ([einzeln](01-Zuege/08-wartebereich-4-zuege-stacker.txt)) – Vor einen Bahnhof setzen (Ostgleis kommt von unten). Vier Spuren für je einen 1-4-Zug, Kettensignal an der Einfahrt. Für mehr Spuren zwei Blaupausen hintereinander oder Zuglimit am Bahnhof erhöhen.
- **Durchgangsbahnhof 1-4 Laden** ([einzeln](01-Zuege/09-durchgangsbahnhof-1-4-laden.txt)) – Durchgangsbahnhof im Ostgleis des Doppelgleises: Ausweichgleis mit Haltestelle rechts, durchfahrende Züge bleiben auf dem Hauptgleis. Zug fährt nach Norden weiter, kein Wenden nötig. Zuglimit 1. Band (rechts, fließt nach Süden) -> Stahlkisten -> Waggons.
- **Durchgangsbahnhof 1-4 Entladen** ([einzeln](01-Zuege/10-durchgangsbahnhof-1-4-entladen.txt)) – Durchgangsbahnhof im Ostgleis des Doppelgleises: Ausweichgleis mit Haltestelle rechts, durchfahrende Züge bleiben auf dem Hauptgleis. Zug fährt nach Norden weiter, kein Wenden nötig. Zuglimit 1. Waggons -> Stahlkisten -> Band (rechts, fließt nach Norden).
- **Flüssigkeitsbahnhof 1-4 Laden (Öl)** ([einzeln](01-Zuege/11-fluessigkeitsbahnhof-1-4-laden-oel.txt)) – Durchgangsbahnhof im Ostgleis des Doppelgleises: Ausweichgleis mit Haltestelle rechts, durchfahrende Züge bleiben auf dem Hauptgleis. Zug fährt nach Norden weiter, kein Wenden nötig. Zuglimit 1. 4 Kesselwagen. Rohöl in die Sammelleitung rechts (oben oder unten anschließen) -> Tanks -> Pumpen -> Waggons.
- **Flüssigkeitsbahnhof 1-4 Entladen (Öl)** ([einzeln](01-Zuege/12-fluessigkeitsbahnhof-1-4-entladen-oel.txt)) – Durchgangsbahnhof im Ostgleis des Doppelgleises: Ausweichgleis mit Haltestelle rechts, durchfahrende Züge bleiben auf dem Hauptgleis. Zug fährt nach Norden weiter, kein Wenden nötig. Zuglimit 1. 4 Kesselwagen. Pumpen -> Tanks/Sammelleitung rechts, dort zur Raffinerie weiterführen.
- **Ladebahnhof 1-4** ([einzeln](01-Zuege/13-ladebahnhof-1-4.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Band (links, fließt nach Norden) -> Stahlkisten -> Waggons.
- **Entladebahnhof 1-4** ([einzeln](01-Zuege/14-entladebahnhof-1-4.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Waggons -> Stahlkisten -> Band (links, fließt nach Süden).
- **Ladebahnhof 2-8** ([einzeln](01-Zuege/15-ladebahnhof-2-8.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Für 2 Loks + 8 Waggons. Band -> Stahlkisten -> Massen-Greifarme -> Waggons.
- **Entladebahnhof 2-8** ([einzeln](01-Zuege/16-entladebahnhof-2-8.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Für 2 Loks + 8 Waggons. Waggons -> Kisten -> Band.

## Wissenschaft

Alle Forschungs-Linien: rot, grün, Militär, blau, lila, gelb und die Planeten-Wissenschaften (Metallurgie, Elektromagnetisch, Agrar, Kryo).

Datei: [`02-Wissenschaft/buch.txt`](02-Wissenschaft/buch.txt)

- **Rote Wissenschaft (10 Montagen)** ([einzeln](02-Wissenschaft/01-rote-wissenschaft-10-montagen.txt)) – Band oben: Eisen + Kupfer (fließt nach Osten). Erste Montage macht Zahnräder aufs zweite Band. Wissenschaft kommt unten raus (1,5/s).
- **Grüne Wissenschaft (12 Montagen)** ([einzeln](02-Wissenschaft/02-gruene-wissenschaft-12-montagen.txt)) – Komplett: Band oben Eisen + grüne Schaltkreise. Oben werden Zahnräder, Bänder und Greifarme gebaut, unten 12 Montagen grüne Wissenschaft (1,5/s), Ausgabe ganz unten.
- **Militär-Wissenschaft (schwarz, 8 Montagen)** ([einzeln](02-Wissenschaft/03-militaer-wissenschaft-schwarz-8-montagen.txt)) – Band 1: panzerbrechende Munition + Granaten, Band 2: Mauern. Wissenschaft unten.
- **Blaue Wissenschaft (12 Montagen)** ([einzeln](02-Wissenschaft/04-blaue-wissenschaft-12-montagen.txt)) – Band 1: rote Schaltkreise + Motoren, Band 2: Schwefel. Wissenschaft unten.
- **Lila Wissenschaft (12 Montagen)** ([einzeln](02-Wissenschaft/05-lila-wissenschaft-12-montagen.txt)) – Band 1: Schienen + Elektroöfen, Band 2: Produktivitätsmodule. Wissenschaft unten.
- **Gelbe Wissenschaft (12 Montagen)** ([einzeln](02-Wissenschaft/06-gelbe-wissenschaft-12-montagen.txt)) – Band 1: Prozessoren + Roboterrahmen, Band 2: Leichtbauteile. Wissenschaft unten.
- **Vulcanus: Metallurgie-Wissenschaft (4 Gießereien)** ([einzeln](02-Wissenschaft/07-vulcanus-metallurgie-wissenschaft-4-giessereien.txt)) – Wolframkarbid + Wolframplatten aufs untere Band, geschmolzenes Kupfer ins Rohr unten. Wissenschaft aufs obere Band.
- **Fulgora: Elektromagnetische Wissenschaft (4)** ([einzeln](02-Wissenschaft/08-fulgora-elektromagnetische-wissenschaft-4.txt)) – Band oben: Superkondensatoren + Akkus. Holmiumlösung in die obere Leitung, Elektrolyt in die untere. Wissenschaft unten.
- **Gleba: Agrarwissenschaft (8 Biokammern)** ([einzeln](02-Wissenschaft/09-gleba-agrarwissenschaft-8-biokammern.txt)) – Band 1: Bioflux + Pentapoden-Eier, Band 2: Nährstoffe. Wissenschaft unten – verdirbt, schnell abtransportieren.
- **Aquilo: Kryo-Wissenschaft (3)** ([einzeln](02-Wissenschaft/10-aquilo-kryo-wissenschaft-3.txt)) – Eis + Lithiumplatten aufs obere Band, kaltes Fluorketon ins Sammelrohr oben, heißes kommt unten raus (zurück zum Kühlen). Wissenschaft aufs untere Band. Aquilo: Wärmeleitungen in allen Lücken, Heizturm links – Festbrennstoff/Raketentreibstoff unter den Brenner-Greifarm legen (Band oder Kiste) oder die Leitungen an eine vorhandene Heizung anschließen.
- **Promethium-Wissenschaft: Biter-Eier (3 gefangene Brutstätten)** ([einzeln](02-Wissenschaft/11-promethium-wissenschaft-biter-eier-3-gefangene-brutstaetten.txt)) – Auf Nauvis. Gefangene Brutstätten (Fangroboter-Rakete auf eine Brutstätte, dann abbauen) fressen Bioflux vom unteren Band und legen Biter-Eier aufs obere. Eier verderben nach 30 min und schlüpfen dann – sofort per Rakete zur Promethium-Plattform, Band nicht stauen lassen.
- **Promethium-Wissenschaft (Plattform, 2 Kryo-Anlagen)** ([einzeln](02-Wissenschaft/12-promethium-wissenschaft-plattform-2-kryo-anlagen.txt)) – Plattform im Nauvis-Orbit (Promethium-Wissenschaft geht nur ohne Schwerkraft). Hub anfordern: Biter-Eier, Quantenprozessoren, Magazine; Promethium-Brocken bringt das Promethium-Schiff (Hub an Hub abwerfen). Je 25 Brocken + 10 Eier + 1 Quantenprozessor = 10 Wissenschaft, zurück in den Hub und per Abwurf zu den Laboren. 4 Frachtbuchten unter dem Hub, weil Brocken nur bis 1 stapeln (Platz für ~130 Brocken). Strom: 56 Solarpanels (im Orbit immer Sonne).

## Schaltkreise

Grüne, rote und blaue Schaltkreise (Prozessoren) bis zu Quantenprozessoren (nur auf Aquilo).

Datei: [`03-Schaltkreise/buch.txt`](03-Schaltkreise/buch.txt)

- **Grüne Schaltkreise (6 Kabel : 4 Schaltkreise)** ([einzeln](03-Schaltkreise/01-gruene-schaltkreise-6-kabel-4-schaltkreise.txt)) – Kupfer aufs obere Band, Eisen auf das Band in der Mitte (2. von unten). Verhältnis 3:2, Schaltkreise ganz unten raus (6/s).
- **Rote Schaltkreise (2 Kabel : 10 Schaltkreise)** ([einzeln](03-Schaltkreise/02-rote-schaltkreise-2-kabel-10-schaltkreise.txt)) – Kupfer aufs obere Band, Kunststoff auf die linke Spur des 3. Bandes (Kabel kommen auf die rechte), grüne Schaltkreise aufs 4. Band. Rote Schaltkreise ganz unten.
- **Prozessoren (blaue Schaltkreise, 8)** ([einzeln](03-Schaltkreise/03-prozessoren-blaue-schaltkreise-8.txt)) – Unteres Band oben: grüne + rote Schaltkreise, Schwefelsäure in das Rohr unten links. Prozessoren aufs oberste Band.
- **Aquilo: Quantenprozessoren (4 E-Magnet-Anlagen)** ([einzeln](03-Schaltkreise/04-aquilo-quantenprozessoren-4-e-magnet-anlagen.txt)) – Oberstes Band: Prozessoren + Wolframkarbid, Band darunter (in der Wärmereihe, teils unterflur): Supraleiter + Kohlenstofffaser. Lithiumplatten auf die linke Spur des unteren Bands, Quantenprozessoren kommen auf die rechte. Kaltes Fluorketon ins Sammelrohr oben, heißes kommt unten raus (zurück zum Kühlen). Geht nur auf Aquilo (Druck). Aquilo: Wärmeleitungen in allen Lücken, Heizturm links – Festbrennstoff/Raketentreibstoff unter den Brenner-Greifarm legen (Band oder Kiste) oder die Leitungen an eine vorhandene Heizung anschließen.

## Schmelzen und Bergbau

Schmelzen mit Stein-, Stahl- und Elektroöfen, Stahl, Bergbaufelder und große Bohrer.

Datei: [`04-Rohstoffe/buch.txt`](04-Rohstoffe/buch.txt)

- **Steinofen-Schmelze 24 (Eisen/Kupfer)** ([einzeln](04-Rohstoffe/01-steinofen-schmelze-24-eisen-kupfer.txt)) – 24 Steinöfen. Unten zwei Querbänder (fließen nach Osten): oberes = Kohle, unteres = Erz, je ein volles Band links einspeisen. Splitter zweigen ab und sortieren Kohle/Erz auf je eine Spur. Nächste Schmelze direkt rechts daneben setzen, die Querbänder laufen durch. Einspeisung von rechts: Blaupause spiegeln (F). Erz von oben: einfach per Kurve auf das untere Querband. Platten kommen links und rechts oben raus. Für Kupfer einfach Kupfererz einspeisen. Eine Spur Erz (7,5/s) = genau 24 Steinöfen.
- **Bergbaufeld 12 Bohrer** ([einzeln](04-Rohstoffe/02-bergbaufeld-12-bohrer.txt)) – 12 elektrische Bohrer, Band in der Mitte (Ausgang oben). Kleine Strommasten. Untereinander setzbar.
- **Schmelze (Matze): 24 Steinöfen** ([einzeln](04-Rohstoffe/03-schmelze-matze-24-steinoefen.txt)) – Von Matze (Sammelbuch auf dem Server). Erz und Kohle auf das Eingangsband.
- **Schmelze (Matze): 48 Steinöfen** ([einzeln](04-Rohstoffe/04-schmelze-matze-48-steinoefen.txt)) – Von Matze (Sammelbuch auf dem Server). Erz und Kohle auf das Eingangsband.
- **Schmelze (Matze): 96 Steinöfen** ([einzeln](04-Rohstoffe/05-schmelze-matze-96-steinoefen.txt)) – Von Matze (Sammelbuch auf dem Server). Erz und Kohle auf die Eingangsbänder.
- **Stahlofen-Schmelze 24 (Eisen/Kupfer)** ([einzeln](04-Rohstoffe/06-stahlofen-schmelze-24-eisen-kupfer.txt)) – 24 Stahlöfen, schnelle Greifarme, Mittelmasten, rotes Band. Unten zwei Querbänder (fließen nach Osten): oberes = Kohle, unteres = Erz, je ein volles Band links einspeisen. Splitter zweigen ab und sortieren Kohle/Erz auf je eine Spur. Nächste Schmelze direkt rechts daneben setzen, die Querbänder laufen durch. Einspeisung von rechts: Blaupause spiegeln (F). Erz von oben: einfach per Kurve auf das untere Querband. Eine Spur Erz (15/s) = genau 24 Stahlöfen.
- **Stahl-Schmelze 24** ([einzeln](04-Rohstoffe/07-stahl-schmelze-24.txt)) – Unten zwei Querbänder (fließen nach Osten): oberes = Kohle, unteres = Eisenplatten, je ein volles Band links einspeisen. Splitter zweigen ab und sortieren Kohle/Eisenplatten auf je eine Spur. Nächste Schmelze direkt rechts daneben setzen, die Querbänder laufen durch. Einspeisung von rechts: Blaupause spiegeln (F). Eisenplatten von oben: einfach per Kurve auf das untere Querband. Stahl kommt außen raus. Eine volle Spur Eisenplatten (15/s) reicht für 24 Stahlöfen.
- **Bergbaufeld 24 Bohrer** ([einzeln](04-Rohstoffe/08-bergbaufeld-24-bohrer.txt)) – 24 elektrische Bohrer, Band in der Mitte (Ausgang oben), Mittelmasten.
- **Schmelze (Matze): 48 Stahlöfen** ([einzeln](04-Rohstoffe/09-schmelze-matze-48-stahloefen.txt)) – Von Matze (Sammelbuch auf dem Server). Erz und Kohle auf das Eingangsband.
- **Schmelze (Matze): 96 Stahlöfen** ([einzeln](04-Rohstoffe/10-schmelze-matze-96-stahloefen.txt)) – Von Matze (Sammelbuch auf dem Server). Erz und Kohle auf die Eingangsbänder.
- **Elektroofen-Schmelze 24 mit Beacons** ([einzeln](04-Rohstoffe/11-elektroofen-schmelze-24-mit-beacons.txt)) – 24 Elektroöfen mit Produktivitätsmodulen, Beacons mit Tempomodulen, Umspannwerke. Mittleres Band = Erz rein (fließt nach Osten), oberes/unteres Band = Platten raus.
- **Großbergbau 12 große Bohrer** ([einzeln](04-Rohstoffe/12-grossbergbau-12-grosse-bohrer.txt)) – Große Bergbaubohrer (Vulcanus) beidseitig an einem Turbo-Band, Umspannwerke.
- **Schmelze (Matze): Hocheffizienzschmelze (64 Elektroöfen, Beacons)** ([einzeln](04-Rohstoffe/13-schmelze-matze-hocheffizienzschmelze-64-elektrooefen-beacons.txt)) – Von Matze (Sammelbuch auf dem Server). Erz auf die Eingangsbänder links.

## Energie

Dampf, Solar, Atomkraft mit Uran-Kette, Fusion.

Datei: [`05-Energie/buch.txt`](05-Energie/buch.txt)

- **Dampfkraftwerk 18 MW** ([einzeln](05-Energie/01-dampfkraftwerk-18-mw.txt)) – Offshore-Pumpe links ans Wasser, 10 Kessel / 20 Dampfmaschinen. Kohle unten auf das Band (fließt nach Osten), Brenner-Greifarme füllen die Kessel.
- **Solarfeld 18x18 (24 Panels / 26 Akkus)** ([einzeln](05-Energie/02-solarfeld-18x18-24-panels-26-akkus.txt)) – Ca. 1,0 MW Tag-und-Nacht-Leistung auf Nauvis (Spitze 1,44 MW). Umspannwerk in der Mitte; Blöcke lückenlos nebeneinander setzen, sie verbinden sich selbst. An ein bestehendes Netz: ein Mast/Umspannwerk in Reichweite (18 Felder).
- **Atomkraftwerk 2x2 (480 MW)** ([einzeln](05-Energie/03-atomkraftwerk-2x2-480-mw.txt)) – 4 Reaktoren (480 MW), 48 Wärmetauscher, 96 Turbinen. Links und rechts außen ans Wasser stellen (4 Offshore-Pumpen). Brennstäbe von Hand oder per Bots einlegen. Achtung: Reaktoren verbrauchen Brennstäbe auch ohne Last – nur nachlegen, wenn Strom gebraucht wird.
- **Fusionskraftwerk 100 MW** ([einzeln](05-Energie/04-fusionskraftwerk-100-mw.txt)) – 1 Fusionsreaktor, 2 Fusionsgeneratoren, Kryo-Anlage kühlt das Fluorketon im Kreis. Zum Start einmal kaltes Fluorketon in die rechte Leitung füllen, Fusionszellen in den Reaktor legen und 10 MW Starthilfe aus dem Netz (oder Akkus) geben. Netto ca. 90 MW (Reaktor braucht selbst 10 MW).
- **Uranverarbeitung (10 Zentrifugen)** ([einzeln](05-Energie/05-uranverarbeitung-10-zentrifugen.txt)) – Uranerz aufs obere Band, U-235 und U-238 kommen gemischt aufs zweite Band (fließt nach Osten). Danach per Filter-Greifarm/Splitter trennen.
- **Kovarex-Anreicherung (4 Zentrifugen)** ([einzeln](05-Energie/06-kovarex-anreicherung-4-zentrifugen.txt)) – Band 1: U-235 + U-238 (zum Anfahren 40 U-235 je Zentrifuge). Ergebnis aufs zweite Band. Langsam (60 s je Durchgang), aber jeder Durchgang bringt +1 U-235.
- **Uran-Brennstäbe (2 Montagen)** ([einzeln](05-Energie/07-uran-brennstaebe-2-montagen.txt)) – Band 1: Eisen + U-235, Band 2: U-238. Brennstäbe aufs dritte Band. Reicht für viele Kraftwerke: ein 2x2 braucht nur 1 Brennstab alle 50 s.
- **Repo-Schiff Aquilo-Schiff mit Atomkraft** ([einzeln](05-Energie/08-repo-schiff-aquilo-schiff-mit-atomkraft.txt)) – 
- **Kernbrennstoff (4 Zentrifugen)** ([einzeln](05-Energie/09-kernbrennstoff-4-zentrifugen.txt)) – Band 1: Raketentreibstoff + U-235. Kernbrennstoff aufs dritte Band – bester Brennstoff für Züge.
- **Brennstab-Wiederaufbereitung (2 Zentrifugen)** ([einzeln](05-Energie/10-brennstab-wiederaufbereitung-2-zentrifugen.txt)) – Band 1: verbrauchte Brennstäbe (aus den Reaktoren). U-238 aufs dritte Band, zurück in die Brennstab-Linie.

## Öl und Chemie

Pumpjacks, Raffinerie, Kohleverflüssigung, Cracken, Kunststoff, Schwefel, Säure, Schmiermittel, Batterien, Festbrennstoff, Raketentreibstoff.

Datei: [`06-Oel/buch.txt`](06-Oel/buch.txt)

- **Kohleverflüssigung (3 Raffinerien)** ([einzeln](06-Oel/01-kohleverfluessigung-3-raffinerien.txt)) – Öl ohne Ölfeld: Kohle aufs Band unten, Schweröl (unteres Rohr) und Dampf (unterstes Rohr) links rein. Oben kommen Schweröl, Leichtöl, Petroleum raus wie bei der Raffinerie. Zum Anfahren etwas Schweröl einfüllen, danach einen Teil des Schweröls von oben nach unten zurückführen.
- **Pumpjack-Feld 8 (Rohöl)** ([einzeln](06-Oel/02-pumpjack-feld-8-rohoel.txt)) – 8 Pumpjacks nebeneinander auf ein Ölfeld setzen (Mitte je auf eine Quelle; Abstände ggf. anpassen). Sammelleitung oben, Ausgang links.
- **Ölraffinerie 5 (fortgeschritten)** ([einzeln](06-Oel/03-oelraffinerie-5-fortgeschritten.txt)) – 5 Raffinerien. Unten links rein: Wasser (obere Leitung) und Rohöl (untere). Oben rechts raus: Schweröl, Leichtöl, Petroleum (von unten nach oben).
- **Cracken Schweröl -> Leichtöl** ([einzeln](06-Oel/04-cracken-schweroel-leichtoel.txt)) – Links rein: Wasser (untere Leitung), Schweröl (obere). Leichtöl kommt unten raus.
- **Cracken Leichtöl -> Petroleum** ([einzeln](06-Oel/05-cracken-leichtoel-petroleum.txt)) – Links rein: Wasser (untere Leitung), Leichtöl (obere). Petroleum kommt unten raus.
- **Kunststoff (8 Chemiewerke)** ([einzeln](06-Oel/06-kunststoff-8-chemiewerke.txt)) – Petroleum oben links rein, Kohle auf das unterste Band, Kunststoff aufs Band darüber.
- **Schwefel (4 Chemiewerke)** ([einzeln](06-Oel/07-schwefel-4-chemiewerke.txt)) – Links rein: Wasser (untere Leitung), Petroleum (obere). Schwefel kommt unten aufs Band.
- **Schwefelsäure (3 Chemiewerke)** ([einzeln](06-Oel/08-schwefelsaeure-3-chemiewerke.txt)) – Band oben: Eisen + Schwefel, Wasserleitung darunter. Säure kommt unten raus.
- **Schmiermittel (2 Chemiewerke)** ([einzeln](06-Oel/09-schmiermittel-2-chemiewerke.txt)) – Schweröl oben links rein, Schmiermittel unten raus.
- **Festbrennstoff aus Petroleum (4 Chemiewerke)** ([einzeln](06-Oel/10-festbrennstoff-aus-petroleum-4-chemiewerke.txt)) – Petroleum ins Rohr oben, Festbrennstoff aufs untere Band. Lohnt, wenn Petroleum übrig ist (sonst aus Leichtöl).
- **Batterien (6 Chemiewerke)** ([einzeln](06-Oel/11-batterien-6-chemiewerke.txt)) – Schwefelsäure oben links, Eisen + Kupfer aufs unterste Band, Batterien darüber.
- **Festbrennstoff aus Leichtöl (4 Chemiewerke)** ([einzeln](06-Oel/12-festbrennstoff-aus-leichtoel-4-chemiewerke.txt)) – Leichtöl oben links rein, Festbrennstoff aufs Band unten.
- **Raketentreibstoff (6)** ([einzeln](06-Oel/13-raketentreibstoff-6.txt)) – Festbrennstoff aufs untere Band, Leichtöl ins Rohr unten. Raketentreibstoff aufs obere Band.

## Zwischenprodukte

Motoren, Elektromotoren, Leichtbauteile, Roboterrahmen, Steinziegel, Beton, Landfüllung.

Datei: [`07-Zwischenprodukte/buch.txt`](07-Zwischenprodukte/buch.txt)

- **Motoren (10 Montagen)** ([einzeln](07-Zwischenprodukte/01-motoren-10-montagen.txt)) – Eisen aufs obere Band, Stahl auf die linke Spur des 3. Bandes. Zahnräder/Rohre werden selbst gebaut. Motoren ganz unten.
- **Steinziegel (8 Steinöfen)** ([einzeln](07-Zwischenprodukte/02-steinziegel-8-steinoefen.txt)) – Unten zwei Querbänder (nach Osten): oberes = Kohle, unteres = Stein, je ein volles Band links einspeisen. Splitter sortieren auf je eine Spur, nächste Schmelze rechts daneben setzen. Von rechts: spiegeln (F). Ziegel kommen auf die Außenbänder. Für Mauern, Beton und Vulcanus-Beton.
- **Beton (4 Montagen)** ([einzeln](07-Zwischenprodukte/03-beton-4-montagen.txt)) – Steinziegel + Eisenerz aufs untere Band, Wasser ins Rohr. Beton aufs obere Band (schnelleres Laufen, Bodenbelag).
- **Landfüllung (4 Montagen)** ([einzeln](07-Zwischenprodukte/04-landfuellung-4-montagen.txt)) – Band 1: Stein (50 je Landfüllung). Landfüllung aufs dritte Band – zum Zuschütten von Wasser (Nauvis, Gleba).
- **Elektromotoren (8)** ([einzeln](07-Zwischenprodukte/05-elektromotoren-8.txt)) – Unteres Band oben: grüne Schaltkreise + Motoren, Schmiermittel ins Rohr unten. Elektromotoren aufs oberste Band.
- **Leichtbauteile (10 Montagen)** ([einzeln](07-Zwischenprodukte/06-leichtbauteile-10-montagen.txt)) – Band 1: Kupfer + Stahl, Band 2: Kunststoff.
- **Roboterrahmen (8 Montagen)** ([einzeln](07-Zwischenprodukte/07-roboterrahmen-8-montagen.txt)) – Band 1: Elektromotoren + Batterien, Band 2: Stahl + grüne Schaltkreise.

## Logistik

Balancer, Main-Bus-Abgriffe, Roboport-Raster.

Datei: [`08-Logistik/buch.txt`](08-Logistik/buch.txt)

- **4-4-Balancer (schnelles Band)** ([einzeln](08-Logistik/01-4-4-balancer-schnelles-band.txt)) – Verteilt 4 Bänder gleichmäßig auf 4. Splitter, dann tauschen die beiden mittleren Bänder (zwei Unterflur-Stufen greifen ineinander, darum schnelle UND Express-Unterflurbänder), dann noch einmal Splitter.
- **Main-Bus: Abgriff Band 2 von 4** ([einzeln](08-Logistik/02-main-bus-abgriff-band-2-von-4.txt)) – 4er-Bus (rote Bänder, fließen nach Norden). Splitter zapft das zweite Band an, Abzweig geht rechts raus; Band 3 und 4 tauchen darunter durch. Für andere Bänder verschieben bzw. spiegeln.
- **Main-Bus: Abgriff rechts mit Vorrang** ([einzeln](08-Logistik/03-main-bus-abgriff-rechts-mit-vorrang.txt)) – Zapft das rechte Band an, der Abzweig hat Vorrang (Splitter-Ausgabepriorität rechts): der Bus bekommt nur, was der Abzweig nicht braucht. Gut für Fabriken, die immer zuerst versorgt werden sollen.
- **Roboport-Raster 2x2** ([einzeln](08-Logistik/04-roboport-raster-2x2.txt)) – 4 Roboports im 48er-Raster, Logistik- und Baubereiche überlappen. Große Strommasten verbinden die Felder (Abstand 24). Mehrere Blöcke lückenlos nebeneinander setzen; Roboter und Kisten selbst ergänzen.

## Militär und Verteidigung

Verteidigungslinie, Artillerie, Mauern und alle Munition: Sprengstoff, Magazine, Raketen, Kanonen-, Artillerie- und Railgun-Munition, Kapseln, Granaten.

Datei: [`09-Militaer/buch.txt`](09-Militaer/buch.txt)

- **Verteidigungslinie 18 (Geschütz/Laser/Flammen)** ([einzeln](09-Militaer/01-verteidigungslinie-18-geschuetz-laser-flammen.txt)) – Gegen Norden ausgerichtet, lückenlos nebeneinander setzen. 2 Reihen Mauer, je 6 Felder ein Geschütz-, Laser- und Flammenwerferturm. Munition aufs hintere Band (fließt nach Osten), Leichtöl/Schweröl/Rohöl in die Leitung links, Strom über die Mittelmasten.
- **Artillerie-Stellung** ([einzeln](09-Militaer/02-artillerie-stellung.txt)) – Artillerieturm mit Kiste (Granaten per Hand/Bots/Zug), Greifarm lädt nach. Reichweite ~7 Chunks, schießt automatisch auf Nester.
- **Munition: Magazine + panzerbrechend** ([einzeln](09-Militaer/03-munition-magazine-panzerbrechend.txt)) – Eisen aufs obere Band, Kupfer auf die linke Spur des 3. Bandes (Magazine kommen auf die rechte), Stahl aufs 4. Band. Panzerbrechende Munition ganz unten.
- **Granaten (6 Montagen)** ([einzeln](09-Militaer/04-granaten-6-montagen.txt)) – Band 1: Kohle + Eisen. Granaten aufs dritte Band.
- **Mauern (4 Montagen)** ([einzeln](09-Militaer/05-mauern-4-montagen.txt)) – Steinziegel aufs obere Band, Mauern aufs dritte Band. Zusammen mit Munition und Granaten genau die Zulieferung für die Militär-Wissenschaft.
- **Munition: Sprengstoff (4 Chemiewerke)** ([einzeln](09-Militaer/06-munition-sprengstoff-4-chemiewerke.txt)) – Kohle + Schwefel aufs untere Band (y 9.5), Wasser ins Rohr oben. Sprengstoff aufs Band darüber. Grundstoff für Raketen, Granaten, Railgun- und Artillerie-Munition.
- **Munition: Raketen (4 Montagen)** ([einzeln](09-Militaer/07-munition-raketen-4-montagen.txt)) – Band 1: Eisenplatten + Sprengstoff. Raketen aufs dritte Band.
- **Munition: Explosivraketen (4 Montagen)** ([einzeln](09-Militaer/08-munition-explosivraketen-4-montagen.txt)) – Band 1: Raketen + Sprengstoff. Explosivraketen aufs dritte Band (für Raketentürme gegen große Asteroiden).
- **Munition: Kanonengranaten (je 3 normal/explosiv)** ([einzeln](09-Militaer/09-munition-kanonengranaten-je-3-normal-explosiv.txt)) – Band 1: Stahl + Kunststoff, Band 2: Sprengstoff. Beide Granaten gemischt aufs dritte Band (für den Panzer).
- **Munition: Schrotpatronen (2 + 2 panzerbrechend)** ([einzeln](09-Militaer/10-munition-schrotpatronen-2-2-panzerbrechend.txt)) – Band 1: Eisen + Kupfer -> Schrotpatronen aufs dritte Band; zweite Reihe macht daraus mit Kupfer + Stahl (Band 4) panzerbrechende.
- **Munition: Flammenwerfer-Munition (2 Chemiewerke)** ([einzeln](09-Militaer/11-munition-flammenwerfer-munition-2-chemiewerke.txt)) – Stahl aufs untere Band, Rohöl ins Rohr oben. Munition aufs Band darüber.
- **Munition: Gift- und Bremskapseln (je 2)** ([einzeln](09-Militaer/12-munition-gift-und-bremskapseln-je-2.txt)) – Band 1: Kohle + Stahl, Band 2: grüne Schaltkreise. Kapseln aufs dritte Band.
- **Munition: Kampfroboter-Kapseln (Verteidiger -> Ablenker)** ([einzeln](09-Militaer/13-munition-kampfroboter-kapseln-verteidiger-ablenker.txt)) – Band 1: Zahnräder + grüne Schaltkreise, Band 2: Panzerbrechende -> Verteidiger aufs dritte Band; zweite Reihe macht mit roten Schaltkreisen (Band 4) Ablenker.
- **Munition: Zerstörer-Kapseln (2 Montagen)** ([einzeln](09-Militaer/14-munition-zerstoerer-kapseln-2-montagen.txt)) – Band 1: Stahl + Prozessoren, Band 2: Ablenker-Kapseln (aus der Kampfroboter-Linie). Zerstörer aufs dritte Band.
- **Munition: Splittergranaten (2 Montagen)** ([einzeln](09-Militaer/15-munition-splittergranaten-2-montagen.txt)) – Band 1: Stahl + Sprengstoff, Band 2: Granaten. Splittergranaten aufs dritte Band.
- **Munition: Uran-Magazine (4 Montagen)** ([einzeln](09-Militaer/16-munition-uran-magazine-4-montagen.txt)) – Band 1: Panzerbrechende + U-238. Uran-Magazine aufs dritte Band – die stärkste Geschützturm-Munition.
- **Munition: Uran-Kanonengranaten (je 2)** ([einzeln](09-Militaer/17-munition-uran-kanonengranaten-je-2.txt)) – Band 1: Kanonengranaten + U-238, Band 2: explosive Kanonengranaten. Beide Uran-Granaten aufs dritte Band.
- **Munition: Railgun-Munition (6 Montagen)** ([einzeln](09-Militaer/18-munition-railgun-munition-6-montagen.txt)) – Band 1: Stahl + Kupferkabel, Band 2: Sprengstoff. Railgun-Munition aufs dritte Band (25 s je Stück – für das Promethium-Schiff per Rakete hochschicken).
- **Munition: Artilleriegranaten (4 Montagen)** ([einzeln](09-Militaer/19-munition-artilleriegranaten-4-montagen.txt)) – Band 1: Sprengstoff + Wolframplatten (Vulcanus), Band 2: Kalzit + Radare. Granaten aufs dritte Band, per Zug zur Artillerie.

## Module, Qualität, Raketensilo

Module Stufe 1 bis 3, Qualitätsmodule, Qualitäts-Schleife, Raketensilo.

Datei: [`10-Module/buch.txt`](10-Module/buch.txt)

- **Module Stufe 1 (je 2x Tempo/Produktivität/Effizienz)** ([einzeln](10-Module/01-module-stufe-1-je-2x-tempo-produktivitaet-effizienz.txt)) – Band 1: rote + grüne Schaltkreise. Module (gemischt) aufs dritte Band. Rezepte einzelner Montagen nach Bedarf umstellen.
- **Module Stufe 2 (je 3x Tempo/Produktivität)** ([einzeln](10-Module/02-module-stufe-2-je-3x-tempo-produktivitaet.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Tempo- und Produktivitätsmodule 1. Für Effizienz 2 eine Spur auf Effizienzmodule umstellen.
- **Tempomodul 3 (4 Montagen)** ([einzeln](10-Module/03-tempomodul-3-4-montagen.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Tempomodule 2 + Wolframkarbid (Vulcanus). Module 3 aufs dritte Band.
- **Produktivitätsmodul 3 (4 Montagen)** ([einzeln](10-Module/04-produktivitaetsmodul-3-4-montagen.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Produktivitätsmodule 2 + Beißer-Eier (Nauvis, verderben – schnell verarbeiten). Module 3 aufs dritte Band.
- **Effizienzmodul 3 (4 Montagen)** ([einzeln](10-Module/05-effizienzmodul-3-4-montagen.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Effizienzmodule 2 + Fäulnis (Gleba). Module 3 aufs dritte Band.
- **Qualitätsmodul 3 (4 Montagen)** ([einzeln](10-Module/06-qualitaetsmodul-3-4-montagen.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Qualitätsmodule 2 + Supraleiter (Fulgora). Module 3 aufs dritte Band.
- **Qualitätsmodule 1 + 2 (je 3 Montagen)** ([einzeln](10-Module/07-qualitaetsmodule-1-2-je-3-montagen.txt)) – Band 1: grüne + rote Schaltkreise, Band 2: Prozessoren + Qualitätsmodule 1 (zum Anfahren; später aus den ersten drei Montagen nachführen).
- **Qualitäts-Schleife (legendäre grüne Schaltkreise)** ([einzeln](10-Module/08-qualitaets-schleife-legendaere-gruene-schaltkreise.txt)) – 5 Montagen (normal bis legendär) mit Qualitätsmodulen 3, 2 Recycler. Frisches Eisen + Kupferkabel aufs oberste Band. Alles, was nicht legendär ist, wird recycelt und kommt als Zutat zurück; legendäre Schaltkreise landen in der Kiste unten links. Für andere Teile in allen 5 Montagen das Rezept umstellen (Qualität je Montage bleibt) und den Filter-Greifarm anpassen. Überlaufkiste rechts ab und zu leeren.
- **Raketensilo** ([einzeln](10-Module/09-raketensilo.txt)) – Silo mit Ladestraße unten (Bänder fließen nach Osten): oberes Band Raketentreibstoff, unteres Band Leichtbauteile + Prozessoren. Dazu passen die Blaupausen Leichtbauteile, Prozessoren und Raketentreibstoff in diesem Buch.

## Raumschiffe

Weltraumwissenschaft im Nauvis-Orbit (klein und groß), Start-Schiff, Transportschiffe, Munitionsschiff, Promethium-Schiff, dazu vorhandene Schiffe aus dem Repo.

Datei: [`11-Raumschiffe/buch.txt`](11-Raumschiffe/buch.txt)

- **Orbit-Wissenschaftsplattform** ([einzeln](11-Raumschiffe/01-orbit-wissenschaftsplattform.txt)) – Erste Plattform, bleibt im Nauvis-Orbit. Am Hub ausrichten. Sammler -> Hub -> Brecher -> Ofen/Montage -> Weltraumwissenschaft im Hub. Munition wird selbst gefertigt (max. 20 im Hub).
- **Start-Schiff (eigene Magazine)** ([einzeln](11-Raumschiffe/02-start-schiff-eigene-magazine.txt)) – Erstes Schiff für Nauvis <-> Vulcanus / Gleba. Am Hub ausrichten. Braucht keine Munition von unten: zwei Eisen-Öfen und eine Montage machen gelbe Magazine direkt aufs Turmband vor den 6 Geschütztürmen (vor dem ersten Flug ein paar Magazine von Hand in die Türme). Treibstoff/Oxidator aus Asteroiden, Wasser aus Eis.
- **Schiff mit eigener Munition (panzerbrechend)** ([einzeln](11-Raumschiffe/03-schiff-mit-eigener-munition-panzerbrechend.txt)) – Am Hub ausrichten. Fertigt panzerbrechende Munition komplett selbst: fortgeschrittene Metall-Verarbeitung liefert Eisen und Kupfer, Elektroöfen machen Eisen, Kupfer und Stahl, zwei Montagen Magazine und Panzerbrechende. Treibstoff/Oxidator wie beim Transportschiff. Ca. 1 Magazin alle 10 s (Stahl ist der Engpass) – füllt die Türme in ruhigen Phasen auf; für Strecken mit Dauerbeschuss zusätzlich Munition per Hub-Anforderung mitnehmen.
- **Weltraumwissenschaft groß (3 Montagen 3)** ([einzeln](11-Raumschiffe/04-weltraumwissenschaft-gross-3-montagen-3.txt)) – Bleibt im Nauvis-Orbit. Am Hub ausrichten. Wie die Orbit-Plattform, aber mit 3 Montagen 3 (gut 5x so viel Weltraumwissenschaft), eigenem Eisen-Ofen, 2 Sammlern und 3 Geschütztürmen. Magazine fertigt sie selbst (max. 20 im Hub).
- **Transportschiff (innere Planeten)** ([einzeln](11-Raumschiffe/05-transportschiff-innere-planeten.txt)) – Für Nauvis <-> Vulcanus / Gleba / Fulgora. Am Hub ausrichten. Treibstoff + Oxidator aus Asteroiden, Wasser aus Eis. Munition per Hub-Anforderung (Magazine/Panzerbrechende) – ein Filter-Greifarm legt sie auf das Turmband.
- **Late-Transporter mit Raketentürmen** ([einzeln](11-Raumschiffe/06-late-transporter-mit-raketentuermen.txt)) – Wie das Transportschiff, zusätzlich drei Raketentürme vorne (für Fulgora/Aquilo-Routen mit großen Asteroiden). Raketen + Magazine per Hub-Anforderung.
- **Promethium-Schiff (Railguns + Fusion)** ([einzeln](11-Raumschiffe/07-promethium-schiff-railguns-fusion.txt)) – Late-Schiff für den Flug zum Zerschmetterten Planeten. Am Hub ausrichten. Baut auf dem Munitionsschiff auf: macht Panzerbrechende selbst aus Asteroiden. Vorne 3 Geschütztürme und 3 Railguns am Turmband; Railgun-Munition legt ein Filter-Greifarm aus dem Hub auf die zweite Bandspur (per Hub-Anforderung nachliefern lassen). Promethium: 3 Sammler im Westflügel holen nur Promethium-Brocken aufs Schlangenband (474 Felder Turbo-Band, gut 3700 Brocken). Brocken stapeln nur bis 1, deshalb lässt ein Greifarm höchstens 10 in den Hub; über Nauvis wirft der Hub sie ab und das Band rückt nach. Der Sammler am Kern holt nur Brocken, von denen im Hub weniger als 10 liegen (Schaltung links am Hub), so bleibt Platz für Munition. Strom: Fusionsflügel hinten links (Reaktor + 2 Generatoren, Kühlung in der Kryo-Anlage). Eine Fusionszelle hält etwa 67 Minuten, ein Stapel (50) also gut 2 Tage: von Hand in den Reaktor. Zum ersten Füllen kalte Fluorketon-Fässer von Hand in die Montage oben (sie leert sie in den Kreislauf, der danach geschlossen bleibt). Zum ersten Anfahren braucht der Reaktor 10 MW: die Solarpanels plus Geduld. Strommasten braucht es auf Plattformen in 2.1 nicht.
- **Repo-Schiff Titan L (alle Planeten außer Aquilo)** ([einzeln](11-Raumschiffe/08-repo-schiff-titan-l-alle-planeten-ausser-aquilo.txt)) – V 1.1
- **Repo-Schiff Dune Messiah (Aquilo)** ([einzeln](11-Raumschiffe/09-repo-schiff-dune-messiah-aquilo.txt)) – To kickstart the reactor remove the foundries and place solar panels. Wait until theres enough water.

by AVADII

[this version has no belt stacking and only level 2 modules]
- **Repo-Plattform Weltraumwissenschaft** ([einzeln](11-Raumschiffe/10-repo-plattform-weltraumwissenschaft.txt)) – 

## Vulcanus

Bergbau, Säure, Gießereien (Platten, Lava, Wolfram).

Datei: [`12-Vulcanus/buch.txt`](12-Vulcanus/buch.txt)

- **Vulcanus: Kalzit-Bergbau (6 große Bohrer)** ([einzeln](12-Vulcanus/01-vulcanus-kalzit-bergbau-6-grosse-bohrer.txt)) – Große Bohrer beidseitig am Turbo-Band, Umspannwerke. Kalzit für Lava-Gießerei und Säure-Neutralisierung.
- **Vulcanus: Wolfram-Bergbau (12 große Bohrer)** ([einzeln](12-Vulcanus/02-vulcanus-wolfram-bergbau-12-grosse-bohrer.txt)) – Wolframerz geht nur mit großen Bohrern. Band in der Mitte, Ausgang oben.
- **Vulcanus: Schwefelsäure-Pumpen (4)** ([einzeln](12-Vulcanus/03-vulcanus-schwefelsaeure-pumpen-4.txt)) – Pumpjacks auf die Schwefelsäure-Quellen setzen (Mitte auf die Quelle). Sammelleitung oben, Ausgang links.
- **Vulcanus: Dampf aus Säure (3 Chemiewerke)** ([einzeln](12-Vulcanus/04-vulcanus-dampf-aus-saeure-3-chemiewerke.txt)) – Säure-Neutralisierung: Schwefelsäure oben, Kalzit aufs Band, Dampf (500 °C) unten raus – für Turbinen oder zu Wasser kondensieren.
- **Vulcanus-Start: Eisenplatten gießen (3 Gießereien)** ([einzeln](12-Vulcanus/05-vulcanus-start-eisenplatten-giessen-3-giessereien.txt)) – Geschmolzenes Eisen (aus der Lava-Gießerei) ins Rohr unten, Eisenplatten aufs obere Band. Zusammen mit Lava-Gießerei, Kalzit-Bergbau und Dampf aus Säure die Grundbasis auf Vulcanus.
- **Vulcanus-Start: Kupferplatten gießen (3 Gießereien)** ([einzeln](12-Vulcanus/06-vulcanus-start-kupferplatten-giessen-3-giessereien.txt)) – Wie Eisen, mit geschmolzenem Kupfer.
- **Vulcanus-Start: Stahl gießen (3 Gießereien)** ([einzeln](12-Vulcanus/07-vulcanus-start-stahl-giessen-3-giessereien.txt)) – Geschmolzenes Eisen ins Rohr unten, Stahl aufs obere Band – ohne Eisenplatten-Umweg.
- **Vulcanus: Lava -> geschmolzenes Eisen (4 Gießereien)** ([einzeln](12-Vulcanus/08-vulcanus-lava-geschmolzenes-eisen-4-giessereien.txt)) – Lava ins Rohr unten links (Offshore-Pumpe am Lavasee), Kalzit aufs Band (rechte Spur). Geschmolzenes Eisen oben links raus, Stein kommt aufs Band.
- **Vulcanus: Lava -> geschmolzenes Kupfer (4 Gießereien)** ([einzeln](12-Vulcanus/09-vulcanus-lava-geschmolzenes-kupfer-4-giessereien.txt)) – Wie Eisen, nur Kupfer.
- **Vulcanus: Wolframplatten (4 Gießereien)** ([einzeln](12-Vulcanus/10-vulcanus-wolframplatten-4-giessereien.txt)) – Wolframerz aufs untere Band, geschmolzenes Eisen ins Rohr unten. Platten aufs obere Band.
- **Vulcanus: Wolframkarbid (6)** ([einzeln](12-Vulcanus/11-vulcanus-wolframkarbid-6.txt)) – Kohlenstoff + Wolframerz aufs untere Band, Schwefelsäure ins Rohr. Karbid aufs obere Band.
- **Vulcanus: Zahnräder gießen (2 Gießereien)** ([einzeln](12-Vulcanus/12-vulcanus-zahnraeder-giessen-2-giessereien.txt)) – Flüssiges Eisen ins Rohr unten, Zahnräder aufs obere Band. Spart Eisenplatten und Montagen.
- **Vulcanus: Eisenstangen gießen (2 Gießereien)** ([einzeln](12-Vulcanus/13-vulcanus-eisenstangen-giessen-2-giessereien.txt)) – Flüssiges Eisen ins Rohr unten, Eisenstangen aufs obere Band.
- **Vulcanus: Kupferkabel gießen (2 Gießereien)** ([einzeln](12-Vulcanus/14-vulcanus-kupferkabel-giessen-2-giessereien.txt)) – Flüssiges Kupfer ins Rohr unten, Kupferkabel aufs obere Band.
- **Vulcanus: Gießerei (Matze) Eisenerz -> Eisenplatten** ([einzeln](12-Vulcanus/15-vulcanus-giesserei-matze-eisenerz-eisenplatten.txt)) – Von Matze (Sammelbuch auf dem Server). Eisenerz und Kalzit aufs Eingangsband.
- **Vulcanus: Gießerei (Matze) Kupfererz -> Kupferplatten** ([einzeln](12-Vulcanus/16-vulcanus-giesserei-matze-kupfererz-kupferplatten.txt)) – Von Matze (Sammelbuch auf dem Server). Kupfererz und Kalzit aufs Eingangsband.
- **Vulcanus: Gießerei (Matze) Eisenerz -> Stahl** ([einzeln](12-Vulcanus/17-vulcanus-giesserei-matze-eisenerz-stahl.txt)) – Von Matze (Sammelbuch auf dem Server). Eisenerz und Kalzit auf die Eingangsbänder (je eine Spur, beim unteren Band andersherum). Für alle 8 Schmelz-Gießereien ein volles Band Erz einspeisen.
- **Vulcanus: Gießerei (Matze) Lava -> Eisenplatten** ([einzeln](12-Vulcanus/18-vulcanus-giesserei-matze-lava-eisenplatten.txt)) – Von Matze (Sammelbuch auf dem Server). Kalzit aufs Band, Lava ins offene Rohr.
- **Vulcanus: Gießerei (Matze) Lava -> Kupferplatten** ([einzeln](12-Vulcanus/19-vulcanus-giesserei-matze-lava-kupferplatten.txt)) – Von Matze (Sammelbuch auf dem Server). Kalzit aufs Band, Lava ins offene Rohr.
- **Vulcanus: Gießerei (Matze) Lava -> Stahl** ([einzeln](12-Vulcanus/20-vulcanus-giesserei-matze-lava-stahl.txt)) – Von Matze (Sammelbuch auf dem Server). Kalzit aufs Band, Lava ins offene Rohr.
- **Vulcanus: Megaschmelze (Matze) 16 Gießereien Kupfer** ([einzeln](12-Vulcanus/21-vulcanus-megaschmelze-matze-16-giessereien-kupfer.txt)) – Von Matze (Sammelbuch auf dem Server). Geschmolzenes Kupfer rechts in die beiden Rohre.

## Fulgora

Schrott-Recycling, Holmium, Supraleiter, Superkondensatoren, Elektrolyt, Blitzsammler.

Datei: [`13-Fulgora/buch.txt`](13-Fulgora/buch.txt)

- **Fulgora: Schrott-Recycling (12 Recycler)** ([einzeln](13-Fulgora/01-fulgora-schrott-recycling-12-recycler.txt)) – Schrott aufs untere Band (fließt nach Osten). Die Recycler legen alles gemischt aufs obere Band – danach mit Filter-Greifarmen/Splittern sortieren.
- **Fulgora: Holmiumplatten (6)** ([einzeln](13-Fulgora/02-fulgora-holmiumplatten-6.txt)) – Holmiumlösung ins Rohr unten, Platten aufs obere Band.
- **Fulgora: Supraleiter (4 E-Magnet-Anlagen)** ([einzeln](13-Fulgora/03-fulgora-supraleiter-4-e-magnet-anlagen.txt)) – Band 1: Kupfer + Kunststoff, Band 2: Holmiumplatten, Leichtöl ins Rohr unten. Supraleiter aufs unterste Band.
- **Fulgora: Superkondensatoren (4 E-Magnet-Anlagen)** ([einzeln](13-Fulgora/04-fulgora-superkondensatoren-4-e-magnet-anlagen.txt)) – Band 1: Batterien + grüne Schaltkreise, Band 2: Holmiumplatten + Supraleiter, Elektrolyt ins Rohr unten. Superkondensatoren aufs unterste Band.
- **Fulgora: Blitzsammler-Feld** ([einzeln](13-Fulgora/05-fulgora-blitzsammler-feld.txt)) – 4 Blitzsammler um ein Umspannwerk, 16 Akkus puffern die Blitzenergie zwischen den Stürmen. Mehrere Felder lückenlos nebeneinander setzen.
- **Fulgora: Elektrolyt (4 E-Magnet-Anlagen)** ([einzeln](13-Fulgora/06-fulgora-elektrolyt-4-e-magnet-anlagen.txt)) – Stein aufs Band, Holmiumlösung ins obere Rohr, Schweröl ins Rohr unten. Elektrolyt kommt aus dem untersten Rohr (Unterflur unter dem Schweröl durch).
- **Fulgora: Holmiumlösung (2 Chemiewerke)** ([einzeln](13-Fulgora/07-fulgora-holmiumloesung-2-chemiewerke.txt)) – Band: Stein + Holmiumerz, Wasser oben. Lösung unten raus.
- **Fulgora: Tesla-Munition (2 E-Magnet-Anlagen)** ([einzeln](13-Fulgora/08-fulgora-tesla-munition-2-e-magnet-anlagen.txt)) – Band oben: Kunststoff + Superkondensatoren, Elektrolyt in die Leitung unten. Munition aufs untere Band (für Tesla-Türme und -Gewehr).

## Gleba

Landwirtschaftstürme, Obst-Verarbeitung, Bioflux, Nährstoffe, Kohlenstofffaser, Pentapoden-Eier.

Datei: [`14-Gleba/buch.txt`](14-Gleba/buch.txt)

- **Gleba: Landwirtschaftstürme Yumako (4)** ([einzeln](14-Gleba/01-gleba-landwirtschaftstuerme-yumako-4.txt)) – Vier Türme an einem Band: Saatgut aufs untere Band, Ernte aufs obere. Nördlich davon Gleba-Boden frei lassen (dort wird gepflanzt). Für Jellynut Saatgut tauschen.
- **Gleba: Yumako/Jellynut-Verarbeitung (6 Biokammern)** ([einzeln](14-Gleba/02-gleba-yumako-jellynut-verarbeitung-6-biokammern.txt)) – Band 1: Yumako + Jellynut, Band 2: Nährstoffe (Brennstoff). Brei, Gelee und Saatgut aufs dritte Band.
- **Gleba: Kohlenstofffaser (6 Biokammern)** ([einzeln](14-Gleba/03-gleba-kohlenstofffaser-6-biokammern.txt)) – Band 1: Kohlenstoff + Yumako-Brei, Band 2: Nährstoffe. Kohlenstofffaser aufs dritte Band.
- **Gleba: Pentapoden-Eier (4 Biokammern)** ([einzeln](14-Gleba/04-gleba-pentapoden-eier-4-biokammern.txt)) – Nährstoffe + ein paar Eier zum Anfahren aufs untere Band, Wasser ins Rohr. Eier aufs obere Band (verderben – schnell weiter).
- **Gleba: Bioflux (8 Biokammern)** ([einzeln](14-Gleba/05-gleba-bioflux-8-biokammern.txt)) – Band 1: Yumako-Brei + Gelee, Band 2: Nährstoffe (Brennstoff der Biokammern). Bioflux unten.
- **Gleba: Nährstoffe aus Fäulnis (4 Biokammern)** ([einzeln](14-Gleba/06-gleba-naehrstoffe-aus-faeulnis-4-biokammern.txt)) – Fäulnis-Verwertung: alle Fäulnis (aus Filter-Greifarmen an den Obst-Bändern) aufs Band 1, Band 2 etwas Nährstoffe zum Anfahren. Nährstoffe kommen unten raus und halten die Biokammern am Laufen.
- **Gleba: Nährstoffe aus Bioflux (4 Biokammern)** ([einzeln](14-Gleba/07-gleba-naehrstoffe-aus-bioflux-4-biokammern.txt)) – Band 1: Bioflux, Band 2: etwas Nährstoffe zum Anfahren. Nährstoffe unten.
- **Gleba: Eisenbakterien-Zucht (4 Biokammern)** ([einzeln](14-Gleba/08-gleba-eisenbakterien-zucht-4-biokammern.txt)) – Band 1: Eisenbakterien + Bioflux, Band 2: Nährstoffe. Aus 1 werden 4 – einen Teil zurück aufs Band 1, der Rest verdirbt zu Eisenerz (direkt in Öfen). Die ersten Bakterien aus Gelee in der Biokammer.
- **Gleba: Kupferbakterien-Zucht (4 Biokammern)** ([einzeln](14-Gleba/09-gleba-kupferbakterien-zucht-4-biokammern.txt)) – Wie Eisenbakterien: Band 1 Kupferbakterien + Bioflux, Band 2 Nährstoffe. Verderben zu Kupfererz. Die ersten aus Yumako-Brei.
- **Gleba: Bioplastik (4 Biokammern)** ([einzeln](14-Gleba/10-gleba-bioplastik-4-biokammern.txt)) – Band 1: Bioflux + Yumako-Brei, Band 2: Nährstoffe. Kunststoff aufs dritte Band.
- **Gleba: Bioschwefel (4 Biokammern)** ([einzeln](14-Gleba/11-gleba-bioschwefel-4-biokammern.txt)) – Band 1: Fäulnis + Bioflux, Band 2: Nährstoffe. Schwefel aufs dritte Band.
- **Gleba: Nährstoffe aus Yumako-Brei (4 Biokammern)** ([einzeln](14-Gleba/12-gleba-naehrstoffe-aus-yumako-brei-4-biokammern.txt)) – Band 1: Yumako-Brei, Band 2: etwas Nährstoffe zum Anfahren. Nährstoffe unten – schnellster Weg zu Nährstoffen am Anfang.
- **Gleba: Kohlenstoff aus Fäulnis (4 Biokammern)** ([einzeln](14-Gleba/13-gleba-kohlenstoff-aus-faeulnis-4-biokammern.txt)) – Band 1: Fäulnis, Band 2: Nährstoffe. Kohlenstoff aufs dritte Band (für Kohlenstofffaser).

## Aquilo

Josuas Startbasis, Heizung, Ammoniak, Lithium, Fluorketon, Fusionszellen.

Datei: [`15-Aquilo/buch.txt`](15-Aquilo/buch.txt)

- **Aquilo: Startbasis (Strom aus Ammoniak, Eisplattformen)** ([einzeln](15-Aquilo/01-aquilo-startbasis-strom-aus-ammoniak-eisplattformen.txt)) – Josuas Startbasis: Offshore-Pumpe links an den Ammoniak-Ozean. Ammoniaklösung -> Eis + Ammoniak, daraus Festbrennstoff und Raketentreibstoff für 2 Heiztürme -> 4 Wärmetauscher -> 7 Turbinen. Rohöl (für Festbrennstoff) unten am Unterflurrohr von einem Pumpjack anschließen. Eis wird zu Eisplattformen. Zum Anfahren Raketentreibstoff in die Heiztürme und kurz Fremdstrom (z. B. Akkus). Das Aufwärmen der vielen Wärmeleitungen auf 500 °C dauert einige Minuten, danach läuft sie von allein (im Test vorgeheizt, 150 s ohne Fremdstrom stabil).
- **Aquilo: Heizturm mit Wärmeleitungen** ([einzeln](15-Aquilo/02-aquilo-heizturm-mit-waermeleitungen.txt)) – Heizturm, Wärmeleitungen 10 Felder in alle Richtungen. Festbrennstoff/Raketentreibstoff aufs kurze Band, Brenner-Greifarm braucht keinen Strom. Gebäude an die Leitungen stellen.
- **Aquilo: Ammoniak + Eis (4 Chemiewerke)** ([einzeln](15-Aquilo/03-aquilo-ammoniak-eis-4-chemiewerke.txt)) – Ammoniaklösung (Offshore-Pumpe) ins Sammelrohr oben, Ammoniak kommt aus dem Sammelrohr unten, Eis aufs untere Band. Aquilo: Wärmeleitungen in allen Lücken, Heizturm links – Festbrennstoff/Raketentreibstoff unter den Brenner-Greifarm legen (Band oder Kiste) oder die Leitungen an eine vorhandene Heizung anschließen.
- **Aquilo: Lithium (4 Chemiewerke)** ([einzeln](15-Aquilo/04-aquilo-lithium-4-chemiewerke.txt)) – Holmiumplatten aufs obere Band, Lithiumsole ins untere der beiden oberen Sammelrohre, Ammoniak ins obere. Lithium aufs untere Band. Aquilo: Wärmeleitungen in allen Lücken, Heizturm links – Festbrennstoff/Raketentreibstoff unter den Brenner-Greifarm legen (Band oder Kiste) oder die Leitungen an eine vorhandene Heizung anschließen.
- **Aquilo: Lithiumplatten (4 Elektroöfen)** ([einzeln](15-Aquilo/05-aquilo-lithiumplatten-4-elektrooefen.txt)) – Lithium aufs obere Band, Lithiumplatten aufs untere. Aquilo: Wärmeleitungen in allen Lücken, Heizturm links – Festbrennstoff/Raketentreibstoff unter den Brenner-Greifarm legen (Band oder Kiste) oder die Leitungen an eine vorhandene Heizung anschließen.
- **Aquilo: Fluorketon (2 Kryo-Anlagen)** ([einzeln](15-Aquilo/06-aquilo-fluorketon-2-kryo-anlagen.txt)) – Festbrennstoff + Lithium aufs obere Band, Fluor (Fluor-Schlot) ins untere Sammelrohr oben, Ammoniak ins obere. Heißes Fluorketon kommt aus dem Sammelrohr unten – in einer Kryo-Anlage (Fluorketon kühlen) zu kaltem machen. Aquilo: Wärmeleitungen in allen Lücken, Heizturm links – Festbrennstoff/Raketentreibstoff unter den Brenner-Greifarm legen (Band oder Kiste) oder die Leitungen an eine vorhandene Heizung anschließen.
- **Aquilo: Fusionszellen (2 Kryo-Anlagen)** ([einzeln](15-Aquilo/07-aquilo-fusionszellen-2-kryo-anlagen.txt)) – Holmium- + Lithiumplatten aufs obere Band, Ammoniak ins Sammelrohr oben. Fusionszellen aufs untere Band. Aquilo: Wärmeleitungen in allen Lücken, Heizturm links – Festbrennstoff/Raketentreibstoff unter den Brenner-Greifarm legen (Band oder Kiste) oder die Leitungen an eine vorhandene Heizung anschließen.
