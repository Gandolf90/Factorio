"""Inhalt der drei Bücher."""
from designs import *

D_TRACK = "Rechtsverkehr: Ostgleis nach Norden, Westgleis nach Süden (Abstand 4 Felder). Passt an alle Bahnhöfe und Kurven dieses Buchs."
D_STATION = ("Endbahnhof mit Wendeschleife am Ende des Doppelgleises: Zug kommt auf dem Ostgleis, wendet in der Schleife "
             "und hält auf dem Westgleis. Zuglimit 1. ")

START = [
    smelter_column("Steinofen-Schmelze 24 (Eisen/Kupfer)", "stone-furnace", 12,
                   desc="24 Steinöfen. Mittleres Band: eine Spur Erz, eine Spur Kohle (fließt nach Norden). Platten kommen links und rechts oben raus. Für Kupfer einfach Kupfererz einspeisen."),
    mining_field("Bergbaufeld 12 Bohrer", 3,
                 desc="12 elektrische Bohrer, Band in der Mitte (Ausgang oben). Kleine Strommasten. Untereinander setzbar."),
    steam_power("Dampfkraftwerk 18 MW", 10,
                desc="Offshore-Pumpe links ans Wasser, 10 Kessel / 20 Dampfmaschinen. Kohle unten auf das Band (fließt nach Osten), Brenner-Greifarme füllen die Kessel."),
    double_track("Doppelgleis gerade 32", 32, desc=D_TRACK),
    double_curve("Doppelgleis Kurve 90°", desc=D_TRACK + " Für Linkskurven die Blaupause spiegeln/drehen."),
    station("Ladebahnhof 1-2", 2, loading=True, name="Erz Laden", desc=D_STATION + "Band (links, fließt nach Norden) -> Kisten -> Waggons."),
    station("Entladebahnhof 1-2", 2, loading=False, name="Erz Entladen", desc=D_STATION + "Waggons -> Kisten -> Band (links, fließt nach Süden)."),
    science_platform("Orbit-Wissenschaftsplattform",
                     desc="Erste Plattform, bleibt im Nauvis-Orbit. Am Hub ausrichten. Sammler -> Hub -> Brecher -> Ofen/Montage -> Weltraumwissenschaft im Hub. Munition wird selbst gefertigt (max. 20 im Hub)."),
]

MITTEL = [
    smelter_column("Stahlofen-Schmelze 24 (Eisen/Kupfer)", "steel-furnace", 12, ins="fast-inserter", pole="medium-electric-pole",
                   belt="fast-transport-belt",
                   desc="24 Stahlöfen, schnelle Greifarme, Mittelmasten, rotes Band. Mittleres Band: eine Spur Erz (15/s = genau 24 Stahlöfen), eine Spur Kohle. Für mehr einfach nebeneinander setzen."),
    smelter_column("Stahl-Schmelze 24", "steel-furnace", 12, ins="fast-inserter", pole="medium-electric-pole",
                   lane2="iron-plate", product="steel-plate", belt="fast-transport-belt",
                   desc="Eisenplatten + Kohle auf das mittlere rote Band, Stahl kommt außen raus. Eine volle Spur Eisenplatten (15/s) reicht für 24 Stahlöfen."),
    mining_field("Bergbaufeld 24 Bohrer", 6, pole="medium-electric-pole",
                 desc="24 elektrische Bohrer, Band in der Mitte (Ausgang oben), Mittelmasten."),
    double_track("Doppelgleis gerade 32", 32, desc=D_TRACK),
    double_curve("Doppelgleis Kurve 90°", desc=D_TRACK),
    station("Ladebahnhof 1-4", 4, loading=True, ins="fast-inserter", name="Erz Laden",
            desc=D_STATION + "Band (links, fließt nach Norden) -> Stahlkisten -> Waggons."),
    station("Entladebahnhof 1-4", 4, loading=False, ins="fast-inserter", name="Erz Entladen",
            desc=D_STATION + "Waggons -> Stahlkisten -> Band (links, fließt nach Süden)."),
    transport_ship("Transportschiff (innere Planeten)",
                   desc="Für Nauvis <-> Vulcanus / Gleba / Fulgora. Am Hub ausrichten. Treibstoff + Oxidator aus Asteroiden, Wasser aus Eis. "
                        "Munition per Hub-Anforderung (Magazine/Panzerbrechende) – ein Filter-Greifarm legt sie auf das Turmband."),
]

LATE = [
    electric_smelter("Elektroofen-Schmelze 24 mit Beacons", 12,
                     desc="24 Elektroöfen mit Produktivitätsmodulen, Beacons mit Tempomodulen, Umspannwerke. Mittleres Band = Erz rein (fließt nach Osten), oberes/unteres Band = Platten raus."),
    big_mining_field("Großbergbau 12 große Bohrer", 6,
                     desc="Große Bergbaubohrer (Vulcanus) beidseitig an einem Turbo-Band, Umspannwerke."),
    double_track("Doppelgleis gerade 32", 32, desc=D_TRACK),
    double_curve("Doppelgleis Kurve 90°", desc=D_TRACK),
    station("Ladebahnhof 2-8", 8, locos=2, loading=True, ins="bulk-inserter", belt="express-transport-belt", pole="medium-electric-pole",
            name="Erz Laden 2-8", desc=D_STATION + "Für 2 Loks + 8 Waggons. Band -> Stahlkisten -> Massen-Greifarme -> Waggons."),
    station("Entladebahnhof 2-8", 8, locos=2, loading=False, ins="bulk-inserter", belt="express-transport-belt", pole="medium-electric-pole",
            name="Erz Entladen 2-8", desc=D_STATION + "Für 2 Loks + 8 Waggons. Waggons -> Kisten -> Band."),
    transport_ship("Late-Transporter mit Raketentürmen", rockets=True,
                   desc="Wie das Transportschiff, zusätzlich drei Raketentürme vorne (für Fulgora/Aquilo-Routen mit großen Asteroiden). Raketen + Magazine per Hub-Anforderung."),
    "Blueprints/Spaceships/LateGame/transport_planets_exept_aquilo.txt",
    "Blueprints/Spaceships/LateGame/aquilo_new.txt",
    "Blueprints/Spaceships/LateGame/aquilo_nuclear_v1.txt",
    "Blueprints/Spaceships/Specialized/white_science_platform.txt",
]

BOOKS = [
    ("Start", "Start – Frühes Spiel", "Nauvis-Start: Schmelzen, Bergbau, Dampfstrom, erste Züge, erste Plattform.", ["stone-furnace", "electric-mining-drill"], START),
    ("Mittel", "Mittel – Ausbau", "Stahlöfen, größere Felder, 1-4-Züge, erstes Transportschiff.", ["steel-furnace", "locomotive"], MITTEL),
    ("Late", "Late – Spätes Spiel", "Elektroöfen mit Beacons, große Bohrer, 2-8-Züge, Late-Schiffe (eigene + vorhandene aus dem Repo).", ["electric-furnace", "thruster"], LATE),
]
