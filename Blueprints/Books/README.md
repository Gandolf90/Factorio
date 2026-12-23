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
- **Kreuzung 4-Wege** ([einzeln](Mittel/07-kreuzung-4-wege.txt)) – Für das Doppelgleis dieses Buchs (Rechtsverkehr, Abstand 4). Kettensignale an den Einfahrten, Signale an den Ausfahrten: Züge fahren nur in die Kreuzung, wenn sie sie auch wieder verlassen können. Alle Fahrtrichtungen inkl. Links- und Rechtsabbieger.
- **T-Kreuzung** ([einzeln](Mittel/08-t-kreuzung.txt)) – Für das Doppelgleis dieses Buchs (Rechtsverkehr, Abstand 4). Kettensignale an den Einfahrten, Signale an den Ausfahrten: Züge fahren nur in die Kreuzung, wenn sie sie auch wieder verlassen können. Durchgehende Strecke Nord-Süd, Abzweig nach Osten in beide Richtungen. Für Westen drehen/spiegeln.
- **Abzweig rechts** ([einzeln](Mittel/09-abzweig-rechts.txt)) – Für das Doppelgleis dieses Buchs (Rechtsverkehr, Abstand 4). Kettensignale an den Einfahrten, Signale an den Ausfahrten: Züge fahren nur in die Kreuzung, wenn sie sie auch wieder verlassen können. Nur Rechtsabbieger (von Süden nach Osten, von Osten nach Norden) – ohne Kreuzungen, für Bahnhofsanbindungen.
- **Wartebereich 4 Züge (Stacker)** ([einzeln](Mittel/10-wartebereich-4-zuege-stacker.txt)) – Vor einen Bahnhof setzen (Ostgleis kommt von unten). Vier Spuren für je einen 1-4-Zug, Kettensignal an der Einfahrt. Für mehr Spuren zwei Blaupausen hintereinander oder Zuglimit am Bahnhof erhöhen.
- **Durchgangsbahnhof 1-4 Laden** ([einzeln](Mittel/11-durchgangsbahnhof-1-4-laden.txt)) – Durchgangsbahnhof im Ostgleis des Doppelgleises: Ausweichgleis mit Haltestelle rechts, durchfahrende Züge bleiben auf dem Hauptgleis. Zug fährt nach Norden weiter, kein Wenden nötig. Zuglimit 1. Band (rechts, fließt nach Süden) -> Stahlkisten -> Waggons.
- **Durchgangsbahnhof 1-4 Entladen** ([einzeln](Mittel/12-durchgangsbahnhof-1-4-entladen.txt)) – Durchgangsbahnhof im Ostgleis des Doppelgleises: Ausweichgleis mit Haltestelle rechts, durchfahrende Züge bleiben auf dem Hauptgleis. Zug fährt nach Norden weiter, kein Wenden nötig. Zuglimit 1. Waggons -> Stahlkisten -> Band (rechts, fließt nach Norden).
- **Flüssigkeitsbahnhof 1-4 Laden (Öl)** ([einzeln](Mittel/13-fluessigkeitsbahnhof-1-4-laden-oel.txt)) – Durchgangsbahnhof im Ostgleis des Doppelgleises: Ausweichgleis mit Haltestelle rechts, durchfahrende Züge bleiben auf dem Hauptgleis. Zug fährt nach Norden weiter, kein Wenden nötig. Zuglimit 1. 4 Kesselwagen. Rohöl in die Sammelleitung rechts (oben oder unten anschließen) -> Tanks -> Pumpen -> Waggons.
- **Flüssigkeitsbahnhof 1-4 Entladen (Öl)** ([einzeln](Mittel/14-fluessigkeitsbahnhof-1-4-entladen-oel.txt)) – Durchgangsbahnhof im Ostgleis des Doppelgleises: Ausweichgleis mit Haltestelle rechts, durchfahrende Züge bleiben auf dem Hauptgleis. Zug fährt nach Norden weiter, kein Wenden nötig. Zuglimit 1. 4 Kesselwagen. Pumpen -> Tanks/Sammelleitung rechts, dort zur Raffinerie weiterführen.
- **Ladebahnhof 1-4** ([einzeln](Mittel/15-ladebahnhof-1-4.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Band (links, fließt nach Norden) -> Stahlkisten -> Waggons.
- **Entladebahnhof 1-4** ([einzeln](Mittel/16-entladebahnhof-1-4.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Waggons -> Stahlkisten -> Band (links, fließt nach Süden).
- **Pumpjack-Feld 8 (Rohöl)** ([einzeln](Mittel/17-pumpjack-feld-8-rohoel.txt)) – 8 Pumpjacks nebeneinander auf ein Ölfeld setzen (Mitte je auf eine Quelle; Abstände ggf. anpassen). Sammelleitung oben, Ausgang links.
- **Verteidigungslinie 18 (Geschütz/Laser/Flammen)** ([einzeln](Mittel/18-verteidigungslinie-18-geschuetz-laser-flammen.txt)) – Gegen Norden ausgerichtet, lückenlos nebeneinander setzen. 2 Reihen Mauer, je 6 Felder ein Geschütz-, Laser- und Flammenwerferturm. Munition aufs hintere Band (fließt nach Osten), Leichtöl/Schweröl/Rohöl in die Leitung links, Strom über die Mittelmasten.
- **Artillerie-Stellung** ([einzeln](Mittel/19-artillerie-stellung.txt)) – Artillerieturm mit Kiste (Granaten per Hand/Bots/Zug), Greifarm lädt nach. Reichweite ~7 Chunks, schießt automatisch auf Nester.
- **Main-Bus: Abgriff Band 2 von 4** ([einzeln](Mittel/20-main-bus-abgriff-band-2-von-4.txt)) – 4er-Bus (rote Bänder, fließen nach Norden). Splitter zapft das zweite Band an, Abzweig geht rechts raus; Band 3 und 4 tauchen darunter durch. Für andere Bänder verschieben bzw. spiegeln.
- **Main-Bus: Abgriff rechts mit Vorrang** ([einzeln](Mittel/21-main-bus-abgriff-rechts-mit-vorrang.txt)) – Zapft das rechte Band an, der Abzweig hat Vorrang (Splitter-Ausgabepriorität rechts): der Bus bekommt nur, was der Abzweig nicht braucht. Gut für Fabriken, die immer zuerst versorgt werden sollen.
- **Roboport-Raster 2x2** ([einzeln](Mittel/22-roboport-raster-2x2.txt)) – 4 Roboports im 48er-Raster, Logistik- und Baubereiche überlappen. Große Strommasten verbinden die Felder (Abstand 24). Mehrere Blöcke lückenlos nebeneinander setzen; Roboter und Kisten selbst ergänzen.
- **Ölraffinerie 5 (fortgeschritten)** ([einzeln](Mittel/23-oelraffinerie-5-fortgeschritten.txt)) – 5 Raffinerien. Unten links rein: Wasser (obere Leitung) und Rohöl (untere). Oben rechts raus: Schweröl, Leichtöl, Petroleum (von unten nach oben).
- **Cracken Schweröl -> Leichtöl** ([einzeln](Mittel/24-cracken-schweroel-leichtoel.txt)) – Links rein: Wasser (untere Leitung), Schweröl (obere). Leichtöl kommt unten raus.
- **Cracken Leichtöl -> Petroleum** ([einzeln](Mittel/25-cracken-leichtoel-petroleum.txt)) – Links rein: Wasser (untere Leitung), Leichtöl (obere). Petroleum kommt unten raus.
- **Kunststoff (8 Chemiewerke)** ([einzeln](Mittel/26-kunststoff-8-chemiewerke.txt)) – Petroleum oben links rein, Kohle auf das unterste Band, Kunststoff aufs Band darüber.
- **Schwefel (4 Chemiewerke)** ([einzeln](Mittel/27-schwefel-4-chemiewerke.txt)) – Links rein: Wasser (untere Leitung), Petroleum (obere). Schwefel kommt unten aufs Band.
- **Schwefelsäure (3 Chemiewerke)** ([einzeln](Mittel/28-schwefelsaeure-3-chemiewerke.txt)) – Band oben: Eisen + Schwefel, Wasserleitung darunter. Säure kommt unten raus.
- **Schmiermittel (2 Chemiewerke)** ([einzeln](Mittel/29-schmiermittel-2-chemiewerke.txt)) – Schweröl oben links rein, Schmiermittel unten raus.
- **Rote Schaltkreise (2 Kabel : 10 Schaltkreise)** ([einzeln](Mittel/30-rote-schaltkreise-2-kabel-10-schaltkreise.txt)) – Kupfer aufs obere Band, Kunststoff auf die linke Spur des 3. Bandes (Kabel kommen auf die rechte), grüne Schaltkreise aufs 4. Band. Rote Schaltkreise ganz unten.
- **Motoren (10 Montagen)** ([einzeln](Mittel/31-motoren-10-montagen.txt)) – Eisen aufs obere Band, Stahl auf die linke Spur des 3. Bandes. Zahnräder/Rohre werden selbst gebaut. Motoren ganz unten.
- **Munition: Magazine + panzerbrechend** ([einzeln](Mittel/32-munition-magazine-panzerbrechend.txt)) – Eisen aufs obere Band, Kupfer auf die linke Spur des 3. Bandes (Magazine kommen auf die rechte), Stahl aufs 4. Band. Panzerbrechende Munition ganz unten.
- **Granaten (6 Montagen)** ([einzeln](Mittel/33-granaten-6-montagen.txt)) – Band 1: Kohle + Eisen. Granaten aufs dritte Band.
- **Mauern (4 Montagen)** ([einzeln](Mittel/34-mauern-4-montagen.txt)) – Steinziegel aufs obere Band, Mauern aufs dritte Band. Zusammen mit Munition und Granaten genau die Zulieferung für die Militär-Wissenschaft.
- **Militär-Wissenschaft (schwarz, 8 Montagen)** ([einzeln](Mittel/35-militaer-wissenschaft-schwarz-8-montagen.txt)) – Band 1: panzerbrechende Munition + Granaten, Band 2: Mauern. Wissenschaft unten.
- **Blaue Wissenschaft (12 Montagen)** ([einzeln](Mittel/36-blaue-wissenschaft-12-montagen.txt)) – Band 1: rote Schaltkreise + Motoren, Band 2: Schwefel. Wissenschaft unten.
- **Transportschiff (innere Planeten)** ([einzeln](Mittel/37-transportschiff-innere-planeten.txt)) – Für Nauvis <-> Vulcanus / Gleba / Fulgora. Am Hub ausrichten. Treibstoff + Oxidator aus Asteroiden, Wasser aus Eis. Munition per Hub-Anforderung (Magazine/Panzerbrechende) – ein Filter-Greifarm legt sie auf das Turmband.

## Late – Spätes Spiel

Elektroöfen mit Beacons, lila/gelbe Wissenschaft, Planeten-Wissenschaften, große Bohrer, 2-8-Züge, Late-Schiffe (eigene + vorhandene aus dem Repo).

Datei: [`Late/buch.txt`](Late/buch.txt)

- **Atomkraftwerk 2x2 (480 MW)** ([einzeln](Late/01-atomkraftwerk-2x2-480-mw.txt)) – 4 Reaktoren (480 MW), 48 Wärmetauscher, 96 Turbinen. Links und rechts außen ans Wasser stellen (4 Offshore-Pumpen). Brennstäbe von Hand oder per Bots einlegen. Achtung: Reaktoren verbrauchen Brennstäbe auch ohne Last – nur nachlegen, wenn Strom gebraucht wird.
- **Fusionskraftwerk 100 MW** ([einzeln](Late/02-fusionskraftwerk-100-mw.txt)) – 1 Fusionsreaktor, 2 Fusionsgeneratoren, Kryo-Anlage kühlt das Fluorketon im Kreis. Zum Start einmal kaltes Fluorketon in die rechte Leitung füllen, Fusionszellen in den Reaktor legen und 10 MW Starthilfe aus dem Netz (oder Akkus) geben. Netto ca. 90 MW (Reaktor braucht selbst 10 MW).
- **Uranverarbeitung (10 Zentrifugen)** ([einzeln](Late/03-uranverarbeitung-10-zentrifugen.txt)) – Uranerz aufs obere Band, U-235 und U-238 kommen gemischt aufs zweite Band (fließt nach Osten). Danach per Filter-Greifarm/Splitter trennen.
- **Kovarex-Anreicherung (4 Zentrifugen)** ([einzeln](Late/04-kovarex-anreicherung-4-zentrifugen.txt)) – Band 1: U-235 + U-238 (zum Anfahren 40 U-235 je Zentrifuge). Ergebnis aufs zweite Band. Langsam (60 s je Durchgang), aber jeder Durchgang bringt +1 U-235.
- **Uran-Brennstäbe (2 Montagen)** ([einzeln](Late/05-uran-brennstaebe-2-montagen.txt)) – Band 1: Eisen + U-235, Band 2: U-238. Brennstäbe aufs dritte Band. Reicht für viele Kraftwerke: ein 2x2 braucht nur 1 Brennstab alle 50 s.
- **Elektroofen-Schmelze 24 mit Beacons** ([einzeln](Late/06-elektroofen-schmelze-24-mit-beacons.txt)) – 24 Elektroöfen mit Produktivitätsmodulen, Beacons mit Tempomodulen, Umspannwerke. Mittleres Band = Erz rein (fließt nach Osten), oberes/unteres Band = Platten raus.
- **Großbergbau 12 große Bohrer** ([einzeln](Late/07-grossbergbau-12-grosse-bohrer.txt)) – Große Bergbaubohrer (Vulcanus) beidseitig an einem Turbo-Band, Umspannwerke.
- **Doppelgleis gerade 32** ([einzeln](Late/08-doppelgleis-gerade-32.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Doppelgleis Kurve 90°** ([einzeln](Late/09-doppelgleis-kurve-90.txt)) – Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs.
- **Ladebahnhof 2-8** ([einzeln](Late/10-ladebahnhof-2-8.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Für 2 Loks + 8 Waggons. Band -> Stahlkisten -> Massen-Greifarme -> Waggons.
- **Entladebahnhof 2-8** ([einzeln](Late/11-entladebahnhof-2-8.txt)) – Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife und hält auf dem Westgleis. Zuglimit 1. Für 2 Loks + 8 Waggons. Waggons -> Kisten -> Band.
- **Lila Wissenschaft (12 Montagen)** ([einzeln](Late/12-lila-wissenschaft-12-montagen.txt)) – Band 1: Schienen + Elektroöfen, Band 2: Produktivitätsmodule. Wissenschaft unten.
- **Gelbe Wissenschaft (12 Montagen)** ([einzeln](Late/13-gelbe-wissenschaft-12-montagen.txt)) – Band 1: Prozessoren + Roboterrahmen, Band 2: Leichtbauteile. Wissenschaft unten.
- **Prozessoren (blaue Schaltkreise, 8)** ([einzeln](Late/14-prozessoren-blaue-schaltkreise-8.txt)) – Unteres Band oben: grüne + rote Schaltkreise, Schwefelsäure in das Rohr unten links. Prozessoren aufs oberste Band.
- **Elektromotoren (8)** ([einzeln](Late/15-elektromotoren-8.txt)) – Unteres Band oben: grüne Schaltkreise + Motoren, Schmiermittel ins Rohr unten. Elektromotoren aufs oberste Band.
- **Leichtbauteile (10 Montagen)** ([einzeln](Late/16-leichtbauteile-10-montagen.txt)) – Band 1: Kupfer + Stahl, Band 2: Kunststoff.
- **Roboterrahmen (8 Montagen)** ([einzeln](Late/17-roboterrahmen-8-montagen.txt)) – Band 1: Elektromotoren + Batterien, Band 2: Stahl + grüne Schaltkreise.
- **Batterien (6 Chemiewerke)** ([einzeln](Late/18-batterien-6-chemiewerke.txt)) – Schwefelsäure oben links, Eisen + Kupfer aufs unterste Band, Batterien darüber.
- **Module Stufe 1 (je 2x Tempo/Produktivität/Effizienz)** ([einzeln](Late/19-module-stufe-1-je-2x-tempo-produktivitaet-effizienz.txt)) – Band 1: rote + grüne Schaltkreise. Module (gemischt) aufs dritte Band. Rezepte einzelner Montagen nach Bedarf umstellen.
- **Module Stufe 2 (je 3x Tempo/Produktivität)** ([einzeln](Late/20-module-stufe-2-je-3x-tempo-produktivitaet.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Tempo- und Produktivitätsmodule 1. Für Effizienz 2 eine Spur auf Effizienzmodule umstellen.
- **Tempomodul 3 (4 Montagen)** ([einzeln](Late/21-tempomodul-3-4-montagen.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Tempomodule 2 + Wolframkarbid (Vulcanus). Module 3 aufs dritte Band.
- **Produktivitätsmodul 3 (4 Montagen)** ([einzeln](Late/22-produktivitaetsmodul-3-4-montagen.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Produktivitätsmodule 2 + Beißer-Eier (Nauvis, verderben – schnell verarbeiten). Module 3 aufs dritte Band.
- **Effizienzmodul 3 (4 Montagen)** ([einzeln](Late/23-effizienzmodul-3-4-montagen.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Effizienzmodule 2 + Fäulnis (Gleba). Module 3 aufs dritte Band.
- **Qualitätsmodul 3 (4 Montagen)** ([einzeln](Late/24-qualitaetsmodul-3-4-montagen.txt)) – Band 1: rote Schaltkreise + Prozessoren, Band 2: Qualitätsmodule 2 + Supraleiter (Fulgora). Module 3 aufs dritte Band.
- **Qualitätsmodule 1 + 2 (je 3 Montagen)** ([einzeln](Late/25-qualitaetsmodule-1-2-je-3-montagen.txt)) – Band 1: grüne + rote Schaltkreise, Band 2: Prozessoren + Qualitätsmodule 1 (zum Anfahren; später aus den ersten drei Montagen nachführen).
- **Qualitäts-Schleife (legendäre grüne Schaltkreise)** ([einzeln](Late/26-qualitaets-schleife-legendaere-gruene-schaltkreise.txt)) – 5 Montagen (normal bis legendär) mit Qualitätsmodulen 3, 2 Recycler. Frisches Eisen + Kupferkabel aufs oberste Band. Alles, was nicht legendär ist, wird recycelt und kommt als Zutat zurück; legendäre Schaltkreise landen in der Kiste unten links. Für andere Teile in allen 5 Montagen das Rezept umstellen (Qualität je Montage bleibt) und den Filter-Greifarm anpassen. Überlaufkiste rechts ab und zu leeren.
- **Festbrennstoff aus Leichtöl (4 Chemiewerke)** ([einzeln](Late/27-festbrennstoff-aus-leichtoel-4-chemiewerke.txt)) – Leichtöl oben links rein, Festbrennstoff aufs Band unten.
- **Raketentreibstoff (6)** ([einzeln](Late/28-raketentreibstoff-6.txt)) – Festbrennstoff aufs untere Band, Leichtöl ins Rohr unten. Raketentreibstoff aufs obere Band.
- **Raketensilo** ([einzeln](Late/29-raketensilo.txt)) – Silo mit Ladestraße unten (Bänder fließen nach Osten): oberes Band Raketentreibstoff, unteres Band Leichtbauteile + Prozessoren. Dazu passen die Blaupausen Leichtbauteile, Prozessoren und Raketentreibstoff in diesem Buch.
- **Vulcanus: Kalzit-Bergbau (6 große Bohrer)** ([einzeln](Late/30-vulcanus-kalzit-bergbau-6-grosse-bohrer.txt)) – Große Bohrer beidseitig am Turbo-Band, Umspannwerke. Kalzit für Lava-Gießerei und Säure-Neutralisierung.
- **Vulcanus: Wolfram-Bergbau (12 große Bohrer)** ([einzeln](Late/31-vulcanus-wolfram-bergbau-12-grosse-bohrer.txt)) – Wolframerz geht nur mit großen Bohrern. Band in der Mitte, Ausgang oben.
- **Vulcanus: Schwefelsäure-Pumpen (4)** ([einzeln](Late/32-vulcanus-schwefelsaeure-pumpen-4.txt)) – Pumpjacks auf die Schwefelsäure-Quellen setzen (Mitte auf die Quelle). Sammelleitung oben, Ausgang links.
- **Vulcanus: Dampf aus Säure (3 Chemiewerke)** ([einzeln](Late/33-vulcanus-dampf-aus-saeure-3-chemiewerke.txt)) – Säure-Neutralisierung: Schwefelsäure oben, Kalzit aufs Band, Dampf (500 °C) unten raus – für Turbinen oder zu Wasser kondensieren.
- **Vulcanus: Lava -> geschmolzenes Eisen (4 Gießereien)** ([einzeln](Late/34-vulcanus-lava-geschmolzenes-eisen-4-giessereien.txt)) – Lava ins Rohr unten links (Offshore-Pumpe am Lavasee), Kalzit aufs Band (rechte Spur). Geschmolzenes Eisen oben links raus, Stein kommt aufs Band.
- **Vulcanus: Lava -> geschmolzenes Kupfer (4 Gießereien)** ([einzeln](Late/35-vulcanus-lava-geschmolzenes-kupfer-4-giessereien.txt)) – Wie Eisen, nur Kupfer.
- **Vulcanus: Wolframplatten (4 Gießereien)** ([einzeln](Late/36-vulcanus-wolframplatten-4-giessereien.txt)) – Wolframerz aufs untere Band, geschmolzenes Eisen ins Rohr unten. Platten aufs obere Band.
- **Vulcanus: Wolframkarbid (6)** ([einzeln](Late/37-vulcanus-wolframkarbid-6.txt)) – Kohlenstoff + Wolframerz aufs untere Band, Schwefelsäure ins Rohr. Karbid aufs obere Band.
- **Vulcanus: Metallurgie-Wissenschaft (4 Gießereien)** ([einzeln](Late/38-vulcanus-metallurgie-wissenschaft-4-giessereien.txt)) – Wolframkarbid + Wolframplatten aufs untere Band, geschmolzenes Kupfer ins Rohr unten. Wissenschaft aufs obere Band.
- **Fulgora: Schrott-Recycling (12 Recycler)** ([einzeln](Late/39-fulgora-schrott-recycling-12-recycler.txt)) – Schrott aufs untere Band (fließt nach Osten). Die Recycler legen alles gemischt aufs obere Band – danach mit Filter-Greifarmen/Splittern sortieren.
- **Fulgora: Holmiumplatten (6)** ([einzeln](Late/40-fulgora-holmiumplatten-6.txt)) – Holmiumlösung ins Rohr unten, Platten aufs obere Band.
- **Fulgora: Supraleiter (4 E-Magnet-Anlagen)** ([einzeln](Late/41-fulgora-supraleiter-4-e-magnet-anlagen.txt)) – Band 1: Kupfer + Kunststoff, Band 2: Holmiumplatten, Leichtöl ins Rohr unten. Supraleiter aufs unterste Band.
- **Fulgora: Superkondensatoren (4 E-Magnet-Anlagen)** ([einzeln](Late/42-fulgora-superkondensatoren-4-e-magnet-anlagen.txt)) – Band 1: Batterien + grüne Schaltkreise, Band 2: Holmiumplatten + Supraleiter, Elektrolyt ins Rohr unten. Superkondensatoren aufs unterste Band.
- **Fulgora: Holmiumlösung (2 Chemiewerke)** ([einzeln](Late/43-fulgora-holmiumloesung-2-chemiewerke.txt)) – Band: Stein + Holmiumerz, Wasser oben. Lösung unten raus.
- **Fulgora: Elektromagnetische Wissenschaft (4)** ([einzeln](Late/44-fulgora-elektromagnetische-wissenschaft-4.txt)) – Band oben: Superkondensatoren + Akkus. Holmiumlösung in die obere Leitung, Elektrolyt in die untere. Wissenschaft unten.
- **Gleba: Landwirtschaftstürme Yumako (4)** ([einzeln](Late/45-gleba-landwirtschaftstuerme-yumako-4.txt)) – Vier Türme an einem Band: Saatgut aufs untere Band, Ernte aufs obere. Nördlich davon Gleba-Boden frei lassen (dort wird gepflanzt). Für Jellynut Saatgut tauschen.
- **Gleba: Yumako/Jellynut-Verarbeitung (6 Biokammern)** ([einzeln](Late/46-gleba-yumako-jellynut-verarbeitung-6-biokammern.txt)) – Band 1: Yumako + Jellynut, Band 2: Nährstoffe (Brennstoff). Brei, Gelee und Saatgut aufs dritte Band.
- **Gleba: Kohlenstofffaser (6 Biokammern)** ([einzeln](Late/47-gleba-kohlenstofffaser-6-biokammern.txt)) – Band 1: Kohlenstoff + Yumako-Brei, Band 2: Nährstoffe. Kohlenstofffaser aufs dritte Band.
- **Gleba: Pentapoden-Eier (4 Biokammern)** ([einzeln](Late/48-gleba-pentapoden-eier-4-biokammern.txt)) – Nährstoffe + ein paar Eier zum Anfahren aufs untere Band, Wasser ins Rohr. Eier aufs obere Band (verderben – schnell weiter).
- **Gleba: Bioflux (8 Biokammern)** ([einzeln](Late/49-gleba-bioflux-8-biokammern.txt)) – Band 1: Yumako-Brei + Gelee, Band 2: Nährstoffe (Brennstoff der Biokammern). Bioflux unten.
- **Gleba: Nährstoffe aus Bioflux (4 Biokammern)** ([einzeln](Late/50-gleba-naehrstoffe-aus-bioflux-4-biokammern.txt)) – Band 1: Bioflux, Band 2: etwas Nährstoffe zum Anfahren. Nährstoffe unten.
- **Gleba: Agrarwissenschaft (8 Biokammern)** ([einzeln](Late/51-gleba-agrarwissenschaft-8-biokammern.txt)) – Band 1: Bioflux + Pentapoden-Eier, Band 2: Nährstoffe. Wissenschaft unten – verdirbt, schnell abtransportieren.
- **Aquilo: Heizturm mit Wärmeleitungen** ([einzeln](Late/52-aquilo-heizturm-mit-waermeleitungen.txt)) – Heizturm, Wärmeleitungen 10 Felder in alle Richtungen. Festbrennstoff/Raketentreibstoff aufs kurze Band, Brenner-Greifarm braucht keinen Strom. Gebäude an die Leitungen stellen.
- **Aquilo: Ammoniak + Eis (4 Chemiewerke)** ([einzeln](Late/53-aquilo-ammoniak-eis-4-chemiewerke.txt)) – Ammoniaklösung (Offshore-Pumpe am Ammoniak-Meer) ins Rohr oben, Ammoniak unten raus, Eis aufs Band.
- **Aquilo: Fusionszellen (2 Kryo-Anlagen)** ([einzeln](Late/54-aquilo-fusionszellen-2-kryo-anlagen.txt)) – Band: Holmium- + Lithiumplatten, Ammoniak ins Rohr unten. Fusionszellen aufs obere Band.
- **Aquilo: Kryo-Wissenschaft (3)** ([einzeln](Late/55-aquilo-kryo-wissenschaft-3.txt)) – Band unten: Eis + Lithiumplatten. Kaltes Fluorketon ins Rohr unten links, heißes Fluorketon kommt oben rechts raus (zum Kühlen zurückführen). Wissenschaft aufs obere Band.
- **Late-Transporter mit Raketentürmen** ([einzeln](Late/56-late-transporter-mit-raketentuermen.txt)) – Wie das Transportschiff, zusätzlich drei Raketentürme vorne (für Fulgora/Aquilo-Routen mit großen Asteroiden). Raketen + Magazine per Hub-Anforderung.
- **Schiff mit eigener Munition (panzerbrechend)** ([einzeln](Late/57-schiff-mit-eigener-munition-panzerbrechend.txt)) – Am Hub ausrichten. Fertigt panzerbrechende Munition komplett selbst: fortgeschrittene Metall-Verarbeitung liefert Eisen und Kupfer, Elektroöfen machen Eisen, Kupfer und Stahl, zwei Montagen Magazine und Panzerbrechende. Treibstoff/Oxidator wie beim Transportschiff. Ca. 1 Magazin alle 10 s (Stahl ist der Engpass) – füllt die Türme in ruhigen Phasen auf; für Strecken mit Dauerbeschuss zusätzlich Munition per Hub-Anforderung mitnehmen.
- **Titan L** – übernommen aus [`Blueprints/Spaceships/LateGame/transport_planets_exept_aquilo.txt`](../../Blueprints/Spaceships/LateGame/transport_planets_exept_aquilo.txt)
- **Dune Messiah - No Stacking** – übernommen aus [`Blueprints/Spaceships/LateGame/aquilo_new.txt`](../../Blueprints/Spaceships/LateGame/aquilo_new.txt)
- **[planet=aquilo]Aquilo Ship[planet=aquilo]** – übernommen aus [`Blueprints/Spaceships/LateGame/aquilo_nuclear_v1.txt`](../../Blueprints/Spaceships/LateGame/aquilo_nuclear_v1.txt)
- **white science platform** – übernommen aus [`Blueprints/Spaceships/Specialized/white_science_platform.txt`](../../Blueprints/Spaceships/Specialized/white_science_platform.txt)
