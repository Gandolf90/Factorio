"""Züge (Kreuzungen, Abzweig, Wartebereich, Durchgangs-/Flüssigkeitsbahnhof), Atomkraft, Verteidigung, Module, Raketensilo."""
from bp import BP, Rail, N, E, S, W, SIZE
from designs import _chunk_limit

MP_ = "medium-electric-pole"

# ------------------------------------------------------------------ Kreuzungen
# Arme im Uhrzeigersinn: 0 = Süd, 1 = West, 2 = Nord, 3 = Ost. Alles wird für den Südarm gezeichnet
# (Einfahrt x=3 nach Norden, Ausfahrt x=-1 nach Süden) und um die Mitte (1,1) gedreht.
ARM = "SWNE"
R_ = 21  # halbe Kantenlänge um (1,1): Gleise von -20 bis 22


def _rc(x, y, k):
    dx, dy = x - 1, y - 1
    for _ in range(k % 4):
        dx, dy = -dy, dx
    return 1 + dx, 1 + dy


def _rail(b, x, y, h, k):
    x, y = _rc(x, y, k)
    return Rail(b, x, y, (h + k) % 4)


def _entry(k):   # Einfahrt des Arms k: Gleisende an der Kante, Fahrtrichtung nach innen
    x, y = _rc(3, 22, k); return dict(x=x, y=y, h=k % 4)


def _exit(k):
    x, y = _rc(-1, 22, k); return dict(ox=x, oy=y, oh=(k + 2) % 4)


def junction(label, arms, turns="LR", desc=""):
    """Kreuzung/Abzweig für Doppelgleis (Rechtsverkehr, Gleisabstand 4). arms z. B. "SWNE" oder "SNE".
    turns: "L" Linksabbieger, "R" Rechtsabbieger. Kettensignale an allen Einfahrten, Signale an allen Ausfahrten."""
    b = BP(label, desc, icons=["rail", "rail-chain-signal"])
    ks = [ARM.index(a) for a in arms]
    moves = []
    for k in ks:
        _rail(b, 3, 22, 0, k).straight(10).signal(chain=True, back=8)    # Einfahrt bis zur ersten Weiche
        _rail(b, -1, 12, 2, k).straight(10).signal(back=2)               # Ausfahrt ab der letzten Zusammenführung
        if (k + 2) % 4 in ks:
            _rail(b, 3, 22, 0, k).straight(42); moves.append((k, (k + 2) % 4))
        if "R" in turns and (k + 3) % 4 in ks:
            _rail(b, 3, 16, 0, k).turn(True); moves.append((k, (k + 3) % 4))
        if "L" in turns and (k + 1) % 4 in ks:
            _rail(b, 3, 12, 0, k).turn(False); moves.append((k, (k + 1) % 4))
    b.sim = {}
    # Testfahrten: pro Variante jede Ausfahrt höchstens einmal, alle Züge gleichzeitig
    groups = {}
    for a, c in moves:
        kind = "geradeaus" if c == (a + 2) % 4 else ("rechts" if c == (a + 3) % 4 else "links")
        groups.setdefault(kind, []).append((a, c))
    b.variants = []
    for kind, ms in groups.items():
        used, cur = set(), []
        for a, c in ms:
            if c in used:
                continue
            used.add(c); cur.append(dict(**_entry(a), **_exit(c)))
        b.variants.append((f"Züge {kind} ({len(cur)})", dict(drives=cur)))
    return b


# ------------------------------------------------------------------ Wartebereich
def stacker(label, lanes=4, desc=""):
    """Wartebereich vor einem Bahnhof auf dem Ostgleis (x=5, nach Norden). Hauptgleis = Spur 1, weitere Spuren
    per S-Kurve nach rechts (Abstand 8, dann je 4). Platz je Spur für einen 1-4-Zug. Westgleis (x=1) läuft durch."""
    b = BP(label, desc, icons=["rail", "rail-chain-signal", "locomotive"])
    Y, YT = 76, 0                       # südlichste Weiche / südlichste Zusammenführung
    n = lanes - 1
    bot, top = Y + 8 * (n - 1) + 6, YT - 8 * (n - 1) - 6
    m = Rail(b, 5, bot, 0).straight(bot - top)
    Rail(b, 5, bot, 0).straight(4).signal(chain=True, back=2)                 # Einfahrt
    Rail(b, 5, YT + 10, 0).straight(2).signal(back=0)                         # Ende Spur 1 (hinter der Weiche)
    Rail(b, 5, Y - 12, 0).straight(2).signal(back=0)                          # Anfang Spur 1
    Rail(b, 1, top, 2).straight(bot - top)
    Rail(b, 1, top, 2).straight(2).signal(back=0)
    Rail(b, 1, bot - 4, 2).straight(2).signal(back=0)
    for i in range(n):
        lv = Y - YT - 36 + 8 * i
        r = Rail(b, 5, Y + 8 * i, 0).half(True).diagonal(2 * i).unhalf().straight(2).signal(back=0).straight(lv - 2)
        r.signal(back=2)
        Rail(b, 5, YT - 8 * i, 2).half(False).diagonal(2 * i).unhalf()
    b.sim = dict(expect_state="wait_signal", inside=(-2, top, 13 + 4 * n, bot - 6))
    b.variants = [("Spur 2 einzeln", dict(expect_state=None, inside=None, drives=[dict(x=5, y=bot, h=0, ox=13, oy=30, oh=0, oext=0)])),
                  ("Spur 4 einzeln", dict(expect_state=None, inside=None, drives=[dict(x=5, y=bot, h=0, ox=21, oy=30, oh=0, oext=0)])),
                  (f"{lanes + 1} Züge 1-4", dict(drives=[dict(x=5, y=bot, h=0, ox=5, oy=top, oh=0, cars=4, trains=lanes + 1, ext=95)]))]
    return b


# ------------------------------------------------------------------ Durchgangsbahnhof
def through_station(label, cars=4, loading=True, fluid=False, name=None, rows=(1, 3, 5), ins="fast-inserter", chest="steel-chest",
                    belt="fast-transport-belt", desc=""):
    """Durchgangsbahnhof am Ostgleis (x=5, nach Norden): Ausweichgleis per S-Kurve nach rechts (x=13) mit Haltestelle,
    Hauptgleis bleibt für durchfahrende Züge frei. Waggons -> Kisten/Band (oder Pumpen/Tanks) auf der Ostseite."""
    st_name = name or label
    b = BP(label, desc, icons=["train-stop", "fluid-wagon" if fluid else chest, "rail"])
    ls = 7 * (cars + 1) + 10; ls += ls % 2       # Länge Ausweichgleis (gerade)
    m = -36 - ls                                # Zusammenführung am Hauptgleis
    bot, top = 6, m - 6
    Rail(b, 5, bot, 0).straight(bot - top)                                   # Hauptgleis
    Rail(b, 5, bot, 0).straight(2).signal(chain=True, back=0)                # Einfahrt
    Rail(b, 5, m - 2, 0).straight(2).signal(back=0)                          # Ausfahrt
    Rail(b, 1, top, 2).straight(bot - top)                                   # Westgleis
    Rail(b, 1, top, 2).straight(2).signal(back=0)
    Rail(b, 1, bot - 2, 2).straight(2).signal(back=2)
    Rail(b, 5, 0, 0).half(True).unhalf().straight(2).signal(back=0).straight(ls - 4).signal(back=0).straight(2)
    Rail(b, 5, m, 2).half(False).unhalf()
    sx, sy = 15, -18 - ls + 6                                                # Haltestelle (2 rechts vom Gleis x=13)
    b.add("train-stop", sx, sy, N, station=st_name, manual_trains_limit=1)
    poles = set()
    for k in range(1, cars + 1):
        c = sy + 3 + 7 * k
        poles.update((c - 3.5, c + 3.5))
        for j in range(6):
            yy = c - 2.5 + j
            if fluid:
                if j in rows: b.add("pump", 15, yy, W if loading else E)       # Pumpe zeigt in Flussrichtung; Reihe 0 dockt nicht an
            else:
                b.add(ins, 14.5, yy, E if loading else W)                    # Greifarm-Richtung = Seite, von der er nimmt
                b.add(chest, 15.5, yy)
                b.add(ins, 16.5, yy, E if loading else W)
        if fluid:
            b.add("storage-tank", 18.5, c)
    y0, y1 = min(poles), max(poles)
    for py in sorted(poles):
        b.add("medium-electric-pole", 14.5, py)
    yy = y1
    while yy > y0:     # Band bzw. Sammelleitung neben der ganzen Waggonreihe
        if fluid:
            b.add("pipe", 16.5, yy - 0.5)
        else:
            b.add(belt, 17.5, yy - 0.5, S if loading else N)
        yy -= 1
    b.autowire()
    wag = "fluid-wagon" if fluid else "cargo-wagon"
    go = dict(x=5, y=bot, h=0, station=st_name, cars=cars, wagon=wag)
    if fluid:
        go.update(check="fluid_loaded" if loading else "fluid_unloaded", fill=None if loading else "crude-oil")
    else:
        go.update(check="loaded" if loading else "unloaded", fill=None if loading else "iron-plate")
    pre = dict(fill_tanks="crude-oil") if fluid and loading else (dict(fill_chests="iron-plate") if loading else {})
    b.sim = dict(power=True, **pre)
    b.variants = [("Zug hält", dict(drives=[go])),
                  ("Durchfahrt während Halt", dict(drives=[dict(go, pos=40), dict(x=5, y=bot, h=0, ox=5, oy=top, oh=0, ext=0)]))]
    return b


# ------------------------------------------------------------------ Atomkraft
def nuclear_2x2(label, hx=12, desc=""):
    """4 Reaktoren im Quadrat (je 3 Nachbarn -> 480 MW). Links und rechts je eine doppelte Wärmeleitung mit
    Wärmetauschern darüber/darunter (1 Tauscher : 2 Turbinen), Wasser per Offshore-Pumpe am Ende jeder Reihe."""
    b = BP(label, desc, icons=["nuclear-reactor", "steam-turbine"])
    for cx in (-2.5, 2.5):
        for cy in (-2.5, 2.5):
            b.add("nuclear-reactor", cx, cy)
    for sd in (1, -1):
        for i in range(hx):
            x = sd * (6.5 + 3 * i)
            b.add("heat-exchanger", x, -2, N); b.add("heat-exchanger", x, 2, S)   # Wärme von der Leitung, Dampf nach außen
            for ty in (-5.5, -10.5, 5.5, 10.5):
                b.add("steam-turbine", x, ty)
        for k in range(5, 5 + 3 * hx):
            b.add("heat-pipe", sd * (k + 0.5), -0.5); b.add("heat-pipe", sd * (k + 0.5), 0.5)
        xe = sd * (5 + 3 * hx + 0.5)
        b.add("offshore-pump", xe, -1.5, E if sd > 0 else W)   # zeigt zum Wasser
        b.add("offshore-pump", xe, 1.5, E if sd > 0 else W)
        for k in range(hx // 6):
            b.add("substation", sd * (14 + 18 * k), -14); b.add("substation", sd * (14 + 18 * k), 14)
    b.add("substation", 0, -7); b.add("substation", 0, 7)
    b.autowire()
    xe = 5 + 3 * hx + 1
    water = [(sd * (x + 0.5), y + 0.5, "water") for sd in (1, -1) for x in range(xe, xe + 8) for y in range(-6, 6)]
    b.sim = dict(sim="nuclear", pre_tiles=water, load_mw=450)
    return b


# ------------------------------------------------------------------ Verteidigung
def defense_wall(label, groups=3, desc=""):
    """Verteidigungslinie nach Norden, aneinanderreihbar (6 Felder je Gruppe): 2 Reihen Mauer, dahinter je Gruppe
    Geschützturm, Laserturm, Flammenwerferturm. Ölleitung durch die Flammenwerfer, Munitionsband hinten."""
    b = BP(label, desc, icons=["stone-wall", "gun-turret", "flamethrower-turret"])
    W_ = 6 * groups
    for x in range(W_):
        b.add("stone-wall", x + 0.5, 0.5); b.add("stone-wall", x + 0.5, 1.5)
        b.add("transport-belt", x + 0.5, 8.5, E)
    for g in range(groups):
        x0 = 6 * g
        b.add("gun-turret", x0 + 1, 4)
        b.add("laser-turret", x0 + 3, 4)
        b.add("flamethrower-turret", x0 + 5, 4.5, N)              # unterste Reihe leitet das Öl seitlich weiter
        for k in range(4):
            b.add("pipe", x0 + k + 0.5, 5.5)
        b.add("long-handed-inserter", x0 + 1.5, 6.5, S)           # Band (y 8.5) -> Geschützturm
        b.add("medium-electric-pole", x0 + 2.5, 6.5)
    b.autowire()
    b.sim = dict(power=True, sim="defense", feeds=[["belt", 0.5, 8.5, "piercing-rounds-magazine", "piercing-rounds-magazine"],
                                                   ["fluid", 0.5, 5.5, "light-oil"]],
                 enemies=dict(name="medium-biter", count=24, x=W_ / 2, y=-35))
    return b


def artillery_post(label, desc=""):
    b = BP(label, desc, icons=["artillery-turret", "artillery-shell"])
    b.add("artillery-turret", 1.5, 1.5)
    b.add("inserter", 1.5, 3.5, S)          # Kiste -> Artillerie
    b.add("steel-chest", 1.5, 4.5)
    b.add("medium-electric-pole", 0.5, 3.5)
    for x in range(-1, 4):                   # kleine Mauer davor
        b.add("stone-wall", x + 0.5, -1.5)
    b.sim = dict(power=True, sim="defense", chest_items=[["artillery-shell", 20]])
    return b


# ------------------------------------------------------------------ Raketensilo
def rocket_silo(label, desc=""):
    """Raketensilo, Bänder unten (fließen nach Osten): oberes Band Raketentreibstoff, unteres Band Leichtbauteile + Prozessoren."""
    b = BP(label, desc, icons=["rocket-silo", "rocket-part"])
    b.add("rocket-silo", 4.5, 4.5, recipe="rocket-part")
    for x in range(9):
        if x == 4:
            b.add("medium-electric-pole", x + 0.5, 9.5)
        elif x % 2 == 0:
            b.add("long-handed-inserter", x + 0.5, 9.5, S)     # unteres Band -> Silo
        else:
            b.add("fast-inserter", x + 0.5, 9.5, S)            # oberes Band -> Silo
    for x in range(-1, 10):
        b.add("fast-transport-belt", x + 0.5, 10.5, E)
        b.add("fast-transport-belt", x + 0.5, 11.5, E)
    b.add("medium-electric-pole", -0.5, 9.5); b.add("medium-electric-pole", 9.5, 9.5)
    b.autowire()
    b.sim = dict(power=True, sim="silo", feeds=[["belt", -0.5, 10.5, "rocket-fuel", "rocket-fuel"],
                                                ["belt", -0.5, 11.5, "low-density-structure", "processing-unit"]])
    return b


# ------------------------------------------------------------------ Qualität
QUAL = ["normal", "uncommon", "rare", "epic", "legendary"]


def _mods(name, n=4):
    return [{"id": {"name": name}, "items": {"in_inventory": [{"inventory": 4, "stack": i} for i in range(n)]}}]


def quality_loop(label, recipe="electronic-circuit", items=("iron-plate", "copper-cable"), desc=""):
    """Qualitäts-Schleife: 5 Montagen (normal bis legendär, je eigenes Rezept-Qualität), Qualitätsmodule 3 in den ersten vier.
    Band A (oben): frische Zutaten nur für die normale Montage. Band B: Zutaten aus den Recyclern (alle Qualitäten),
    jede Montage nimmt nur ihre Qualität. Band O (unten, fließt nach Westen): Produkte -> Filter holt Legendäre raus,
    der Rest geht in 2 Recycler (mit Qualitätsmodulen), die ihr Ergebnis wieder vorne auf Band B legen."""
    b = BP(label, desc, icons=["recycler", "quality-module-3", recipe])
    n = len(QUAL)
    L = 3 * n + 1
    for x in range(0, L):
        b.add("fast-transport-belt", x + 0.5, 0.5, E)               # A
    for x in range(-5, L):
        b.add("fast-transport-belt", x + 0.5, 1.5, E)               # B
    b.add("steel-chest", L + 0.5, 1.5)                               # Überlauf von B
    for x in range(L - 1, -6, -1):
        b.add("fast-transport-belt", x + 0.5, 7.5, W)               # O
    for k, q in enumerate(QUAL):
        x = 3 * k
        b.add("assembling-machine-3", x + 1.5, 4.5, recipe=recipe, recipe_quality=q,
              items=_mods("quality-module-3") if q != "legendary" else _mods("speed-module-3"))
        if k == 0:
            b.add("long-handed-inserter", x + 0.5, 2.5, N)           # A -> normale Montage
        b.add("fast-inserter", x + 1.5, 2.5, N)                      # B -> Montage (nur passende Qualität)
        b.add("fast-inserter", x + 1.5, 6.5, N)                      # Montage -> O
        if k % 2 == 0:
            b.add(MP_, x + 2.5, 2.5); b.add(MP_, x + 2.5, 6.5)
    leg = [{"index": 1, "name": recipe, "quality": "legendary", "comparator": "="}]
    b.add("fast-inserter", -0.5, 8.5, N, use_filters=True, filters=leg)   # Legendäre -> Kiste
    b.add("steel-chest", -0.5, 9.5)
    for rx in (-2, -4):
        b.add("recycler", rx, 4, N, items=_mods("quality-module-3"))  # legt das Ergebnis vorne auf Band B
        b.add("fast-inserter", rx - 0.5, 6.5, S)                      # O -> Recycler
    b.add(MP_, -0.5, 4.5); b.add(MP_, -5.5, 4.5); b.add(MP_, 0.5, 8.5)
    b.autowire()
    b.sim = dict(power=True, sim="quality", feeds=[["belt", 0.5, 0.5, items[0], items[1]]])
    return b


# ------------------------------------------------------------------ Fusion
def fusion_plant(label, desc=""):
    """1 Fusionsreaktor + 2 Fusionsgeneratoren (100 MW, Reaktor braucht selbst 10 MW). Heißes Fluorketon geht in
    eine Kryo-Anlage (Kühlen), kaltes zurück in den Reaktor. Brennstoff: Fusionszellen."""
    b = BP(label, desc, icons=["fusion-reactor", "fusion-generator"])
    b.add("fusion-reactor", 0, 0)
    for gx in (0.5, -2.5):
        b.add("fusion-generator", gx, -5.5, N)        # Plasma kommt unten aus dem Reaktor
    b.add("pipe", 1.5, -8.5); b.add("pipe", -3.5, -8.5)  # heißes Fluorketon (nicht die Plasma-Ausgänge in der Mitte)
    for x in range(-4, 2):
        b.add("pipe", x + 0.5, -9.5)
    b.add("cryogenic-plant", -0.5, -12.5, N, recipe="fluoroketone-cooling")
    for x in range(-3, 4):
        b.add("pipe", x + 0.5, -15.5)                 # kalt
    for y in range(-15, -1):
        b.add("pipe", 3.5, y + 0.5)
    b.add("substation", 5, -6)
    b.sim = dict(sim="fusion", load_mw=80, start_mw=15, feeds=[["fluid", 3.5, -1.5, "fluoroketone-cold"]], feed_ticks=600)
    return b


# ------------------------------------------------------------------ Logistik
def roboport_grid(label, desc=""):
    """2x2 Roboports im 48er-Raster (Logistikbereiche berühren sich), Strom über große Masten (Abstand 24).
    Lückenlos aneinanderreihbar."""
    b = BP(label, desc, icons=["roboport", "big-electric-pole"])
    for ox in (0, 48):
        for oy in (0, 48):
            b.add("roboport", ox, oy)
            b.add("big-electric-pole", ox - 3, oy)        # versorgt den Roboport
            b.add("big-electric-pole", ox + 21, oy)
            b.add("big-electric-pole", ox - 3, oy + 24)
    b.autowire()
    b.sim = dict(power=True, sim="robo", logistic=dict(robots=(0, 0), provider=(50, 50), requester=(2, 3), item="iron-plate"))
    return b


def bus_tap(label, k=1, priority=False, belt="fast-transport-belt", ug="fast-underground-belt", splitter="fast-splitter", desc=""):
    """Main-Bus mit 4 Bändern (nach Norden, x=0..3). Band k wird per Splitter angezapft, der Abzweig geht nach Osten
    raus; die Bänder rechts davon tauchen per Unterflur darunter durch. priority: Abzweig hat Vorrang."""
    b = BP(label, desc, icons=[splitter, belt])
    H = 10
    for j in range(4):
        x = j + 0.5
        for y in range(H):
            yc = -y - 0.5
            if j == k + 1 and -5.5 <= yc <= -2.5 or j > k + 1 and -5.5 <= yc <= -3.5 or j == k and yc == -3.5:
                continue
            b.add(belt, x, yc, N)
        if j == k + 1:
            b.add(ug, x, -2.5, N, type="input"); b.add(ug, x, -5.5, N, type="output")
        elif j > k + 1:
            b.add(ug, x, -3.5, N, type="input"); b.add(ug, x, -5.5, N, type="output")
    kw = dict(output_priority="right") if priority else {}
    b.add(splitter, k + 1, -3.5, N, **kw)
    if k == 3:
        b.add(belt, 4.5, -4.5, E)
    for x in range(k + 1, 8):
        if not (k == 3 and x == 4):
            b.add(belt, x + 0.5, -4.5, E)
    items = ["iron-plate", "copper-plate", "coal", "stone"]
    b.sim = dict(sim="belts", feeds=[["belt", j + 0.5, -0.5, items[j], items[j]] for j in range(4)],
                 expect_belts=[[j + 0.5, -H + 0.5, items[j]] for j in range(4)] + [[7.5, -4.5, items[k]]])
    return b


# ------------------------------------------------------------------ Late-Raumschiffe
from designs import _platform_power


def _ship_south(b):
    """Treibstoff/Oxidator-Chemie + 2 Triebwerke südlich des Hubs (wie Transportschiff)."""
    P, G = "pipe", "pipe-to-ground"
    b.add("chemical-plant", -2.5, 6.5, E, recipe="thruster-fuel"); b.add("inserter", -2.5, 4.5, N)
    b.add("chemical-plant", 2.5, 6.5, W, recipe="thruster-oxidizer"); b.add("inserter", 2.5, 4.5, N)
    b.add(G, -0.5, 4.5, S)
    for y in (5.5, 6.5, 7.5):
        b.add(P, -0.5, y); b.add(P, 0.5, y)
    for y in range(5, 11):
        b.add(P, -4.5, y + 0.5)
    for x in (-5.5, -3.5, -2.5, -1.5, -0.5, 0.5, 1.5):
        b.add(P, x, 10.5)
    for y in (11.5, 12.5, 13.5):
        b.add(P, -5.5, y); b.add(P, 1.5, y)
    for y in range(5, 13):
        b.add(P, 4.5, y + 0.5)
    b.add(P, -0.5, 12.5); b.add(P, -0.5, 13.5)
    b.add(G, 0.5, 12.5, W); b.add(G, 2.5, 12.5, E)
    for x in (3.5, 5.5, 6.5):
        b.add(P, x, 12.5)
    b.add(P, 6.5, 13.5)
    b.add("thruster", -3, 15.5, N); b.add("thruster", 4, 15.5, N)


def ammo_ship(label, desc="", piercing=True):
    """Schiff mit eigener Munitionsfertigung: fortgeschrittene Metall-Verarbeitung (Eisen + Kupfer), Elektroöfen für
    Eisen/Kupfer/Stahl, Montagen für Magazine und Panzerbrechende. Frachtbucht-Flügel im Osten = mehr Platz am Hub."""
    b = BP(label, desc, icons=["piercing-rounds-magazine", "space-platform-hub", "gun-turret"])
    b.add("space-platform-hub", 0, 0)
    # Norden: Brecher, Eisschmelze (Wasser unter dem Hub nach Süden)
    b.add("crusher", -3, -6.5, N, recipe="advanced-metallic-asteroid-crushing" if piercing else "metallic-asteroid-crushing")
    b.add("inserter", -3.5, -4.5, S); b.add("inserter", -2.5, -4.5, N)
    b.add("medium-electric-pole", -1.5, -4.5)
    b.add("chemical-plant", 0.5, -6.5, N, recipe="ice-melting"); b.add("inserter", 0.5, -4.5, S)
    b.add("pipe-to-ground", -0.5, -4.5, N)
    b.add("crusher", 3, -6.5, N, recipe="carbonic-asteroid-crushing")
    b.add("inserter", 2.5, -4.5, S); b.add("inserter", 3.5, -4.5, N)
    # Westen: Sammler, Oxid-Brecher (quer)
    b.add("asteroid-collector", -6.5, -2.5, W); b.add("inserter", -4.5, -2.5, W)
    b.add("crusher", -6.5, 2, E, recipe="oxide-asteroid-crushing")
    b.add("inserter", -4.5, 1.5, E); b.add("inserter", -4.5, 2.5, W)

    def filt(*names):
        return dict(use_filters=True, filters=[{"index": i + 1, "name": n} for i, n in enumerate(names)])
    # Osten: Munitionskette (Greifarme können nur aus dem Hub nehmen, nicht aus Frachtbuchten)
    b.add("electric-furnace", 6.5, -2.5)                                              # Eisen
    b.add("fast-inserter", 4.5, -3.5, W, **filt("iron-ore")); b.add("fast-inserter", 4.5, -2.5, E)
    b.add("assembling-machine-2", 6.5, 3.5, recipe="firearm-magazine")                # Magazine aus Hub-Eisen
    b.add("fast-inserter", 4.5, 2.5, W)
    if piercing:
        b.add("electric-furnace", 6.5, 0.5)                                               # Kupfer
        b.add("fast-inserter", 4.5, -0.5, W, **filt("copper-ore"))
        b.add("electric-furnace", 10.5, -2.5)                                             # Stahl aus dem Eisen-Ofen
        b.add("fast-inserter", 8.5, -2.5, W)
        b.add("assembling-machine-2", 10.5, 1.5, recipe="piercing-rounds-magazine")
        b.add("fast-inserter", 10.5, -0.5, N)                                             # Stahl -> Montage
        b.add("fast-inserter", 8.5, 0.5, W)                                               # Kupfer -> Montage
        b.add("fast-inserter", 8.5, 2.5, W)                                               # Magazine -> Montage
        b.add("fast-inserter", 10.5, 3.5, N)                                              # Panzerbrechende -> Turmband
        for x in (10.5, 11.5, 12.5):
            b.add("transport-belt", x, 4.5, E)
    else:   # Start: zweiter Eisen-Ofen, gelbe Magazine direkt aufs Turmband
        b.add("electric-furnace", 6.5, 0.5)
        b.add("fast-inserter", 4.5, -0.5, W, **filt("iron-ore")); b.add("fast-inserter", 4.5, 0.5, E)
        b.add("fast-inserter", 8.5, 4.5, W)
        for x in (9.5, 10.5, 11.5, 12.5):
            b.add("transport-belt", x, 4.5, E)
    b.add("medium-electric-pole", 4.5, 1.5); b.add("medium-electric-pole", 8.5, -1.5); b.add("medium-electric-pole", 12.5, -0.5)
    XC = 13.5
    for y in range(4, -16, -1):
        b.add("transport-belt", XC, y + 0.5, N)
    b.add("transport-belt", XC, -15.5, W)
    for x in range(int(XC) - 1, -13, -1):
        b.add("transport-belt", x + 0.5, -15.5, W)
    for tx in (-10, -6, -2, 2, 6, 10):
        b.add("gun-turret", tx, -18); b.add("inserter", tx - 0.5, -16.5, S)
    for px in (-8.5, -0.5, 8.5):
        b.add("medium-electric-pole", px, -16.5)
    _ship_south(b)
    for px, py in ((-4.5, -4.5), (4.5, -4.5), (-4.5, 4.5), (4.5, 4.5)):
        b.add("medium-electric-pole", px, py)
    xs = [-12.5, -9.5, -6.5, -3.5, -0.5, 2.5, 5.5, 8.5, 11.5]
    _platform_power(b, xs, (-9.5, -13.5), (-7.5, -0.5, 6.5), -11.5)
    for side_xs, px in (((-7.5, -10.5, -13.5), -10.5), ((8.5, 11.5, 14.5), 11.5)):
        _platform_power(b, side_xs, (6.5, 10.5), (px,), 8.5)
        _platform_power(b, side_xs, (13.5, 17.5), (px,), 15.5)
    b.fill_tiles("space-platform-foundation")
    b.autowire()
    _chunk_limit(b)
    made = ["copper-plate", "steel-plate", "firearm-magazine", "piercing-rounds-magazine"] if piercing else ["iron-plate", "firearm-magazine"]
    b.sim = dict(platform=True, sim="hub", turrets_min=1 if piercing else 4, expect=[], expect_made=made,
                 hub_items=[("metallic-asteroid-chunk", 30), ("carbonic-asteroid-chunk", 15), ("oxide-asteroid-chunk", 15)])
    return b


# ------------------------------------------------------------------ Planeten
from designs2 import _belt, _feed, MP, em_science


def pumpjack_field(label, n, resource="crude-oil", planet=None, desc=""):
    """Pumpjacks in einer Reihe, Sammelleitung oben (fließt nach Westen raus), Mittelmasten unten."""
    b = BP(label, desc, icons=["pumpjack", resource if resource != "sulfuric-acid-geyser" else "sulfuric-acid"])
    pts = []
    for k in range(n):
        cx = 3 * k + 1.5
        b.add("pumpjack", cx, 1.5, N)          # Ausgang oben rechts
        pts.append([cx, 1.5, resource])
    for x in range(-1, 3 * n):
        b.add("pipe", x + 0.5, -0.5)
    for k in range(0, 3 * n, 6):
        b.add(MP, k + 2.5, 3.5)
    b.autowire()
    product = {"crude-oil": "crude-oil", "sulfuric-acid-geyser": "sulfuric-acid", "lithium-brine": "lithium-brine", "fluorine-vent": "fluorine"}[resource]
    b.sim = dict(power=True, sim="pump", product=product, res_points=pts, planet=planet)
    return b


def scrap_recycling(label, n, desc=""):
    """Fulgora: Recycler nebeneinander, Schrott-Band unten (fließt nach Osten), Recycler legen das Ergebnis oben aufs Band."""
    b = BP(label, desc, icons=["recycler", "scrap"])
    L = 2 * n
    _belt(b, -2.5, 0, L, "turbo-transport-belt")     # Ausgabe (gemischt -> sortieren)
    _belt(b, 3.5, 0, L, "turbo-transport-belt")      # Schrott
    for k in range(n):
        cx = 2 * k + 1
        b.add("recycler", cx, 0, N)
        b.add("fast-inserter", cx - 0.5, 2.5, S)
        if k % 3 == 0:
            b.add(MP, cx + 0.5, 2.5)
    b.autowire()
    _feed(b, "belt", 0.5, 3.5, "scrap", "scrap")
    b.sim.update(power=True, sim="craft", planet="fulgora")
    return b


def em_row(label, recipe, n, A=("", ""), B=("", ""), fluid="", planet="fulgora", desc=""):
    """E-Magnet-Anlagen: Band A (y .5) und B (y 1.5) rein, Flüssigkeit unten (y 9.5), Ausgabe aufs Band y 10.5."""
    b = BP(label, desc, icons=["electromagnetic-plant", recipe])
    L = 6 * n
    _belt(b, 0.5, 0, L, "turbo-transport-belt"); _belt(b, 1.5, 0, L, "turbo-transport-belt")
    _belt(b, 10.5, 0, L, "turbo-transport-belt")
    for x in range(0, L):
        b.add("pipe", x + 0.5, 9.5)
    for k in range(n):
        cx = 6 * k + 3
        b.add("electromagnetic-plant", cx, 6, N, recipe=recipe)
        b.add("long-handed-inserter", cx - 1.5, 3.5, N)      # B -> Anlage
        b.add("long-handed-inserter", cx - 0.5, 2.5, N)      # A -> Anlage
        b.add(MP, cx + 1.5, 3.5)
        for y in (6.5, 7.5, 8.5):
            b.add("pipe", cx - 2.5, y)
        b.add("long-handed-inserter", cx - 0.5, 8.5, N)      # Anlage -> Band unten
        b.add(MP, cx + 1.5, 8.5)
    b.autowire()
    _feed(b, "belt", 0.5, 0.5, A[0], A[1]); _feed(b, "belt", 0.5, 1.5, B[0], B[1])
    if fluid:
        _feed(b, "fluid", 0.5, 9.5, fluid)
    b.sim.update(power=True, sim="craft", planet=planet)
    return b


def agri_towers(label, n, seed="yumako-seed", desc=""):
    """Gleba: Landwirtschaftstürme in einer Reihe (Abstand 9), Saatgut-Band unten (y 2.5), Ernte aufs Band y 1.5.
    Nördlich davon muss Gleba-Boden frei bleiben."""
    b = BP(label, desc, icons=["agricultural-tower", seed])
    L = 9 * n
    _belt(b, 1.5, 0, L, "turbo-transport-belt"); _belt(b, 2.5, 0, L, "turbo-transport-belt")
    for k in range(n):
        cx = 9 * k + 4.5
        b.add("agricultural-tower", cx, -1.5)
        b.add("long-handed-inserter", cx - 1, 0.5, S)        # Saatgut (y 2.5) -> Turm
        b.add("fast-inserter", cx + 1, 0.5, N)               # Ernte -> Band y 1.5
        b.add(MP, cx, 0.5)
    b.autowire()
    soil = [(x + 0.5, y + 0.5, "natural-yumako-soil") for x in range(-6, L + 6) for y in range(-16, -3)]
    _feed(b, "belt", 0.5, 2.5, seed, seed)
    b.sim.update(power=True, sim="farm", planet="gleba", pre_tiles=soil)
    return b


def heating_cross(label, arm=10, desc=""):
    """Aquilo: Heizturm mit Wärmeleitungen in alle vier Richtungen, Brennstoff per Brenner-Greifarm (braucht keinen Strom)."""
    b = BP(label, desc, icons=["heating-tower", "heat-pipe"])
    b.add("heating-tower", 1.5, 1.5)
    for k in range(arm):
        b.add("heat-pipe", 1.5, -0.5 - k); b.add("heat-pipe", 1.5, 3.5 + k)
        b.add("heat-pipe", -0.5 - k, 1.5); b.add("heat-pipe", 3.5 + k, 1.5)
    b.add("burner-inserter", 0.5, -0.5, N)
    b.add("heat-pipe", -0.5, -0.5); b.add("heat-pipe", -0.5, 0.5)    # wärmt das Brennstoff-Band (Aquilo)
    b.add("transport-belt", -0.5, -1.5, E); b.add("transport-belt", 0.5, -1.5, E)
    _feed(b, "belt", -0.5, -1.5, "solid-fuel", "solid-fuel")
    b.sim.update(sim="heat", planet="aquilo")
    return b




# ------------------------------------------------------------------ Blaupausen aus dem Repo (mit Test)
def repo_bp(path, label, desc="", icons=None, **sim):
    """Vorhandene Blaupause aus dem Repo laden, damit sie wie die eigenen gebaut und simuliert wird."""
    import os
    from bp import decode
    o = decode(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), path)).read().strip())["blueprint"]
    b = BP(label, desc or o.get("description", ""), icons=icons or [(i["signal"].get("type"), i["signal"]["name"]) for i in o.get("icons", [])][:4])
    b.ents = o["entities"]
    for e in b.ents:   # Rezepte, die in 2.1 umbenannt wurden (sonst fehlt das Gebäude nach dem Import)
        e["recipe"] = {"molten-iron": "iron-ore-melting", "molten-copper": "copper-ore-melting"}.get(e.get("recipe"), e.get("recipe")) if "recipe" in e else None
        if e["recipe"] is None: del e["recipe"]
    b.wires = o.get("wires", [])
    for t in o.get("tiles", []):
        b.tile(t["name"], t["position"]["x"], t["position"]["y"])
    b.sim.update(sim, lax_import=True)   # fremde Blaupausen: Import-Warnungen (z. B. ältere Version) erlaubt
    return b


def aquilo_starter(label, desc=""):
    """Josuas Aquilo-Startbasis: Offshore-Pumpe am Ammoniak-Ozean, Heiztürme -> Wärmetauscher -> Turbinen,
    Ammoniak zu Festbrennstoff/Raketentreibstoff für die Heiztürme, Eisplattformen. Versorgt sich selbst mit Strom."""
    b = repo_bp("Blueprints/Planets/Aquilo/StarterBases/aquilo_starter_v1.txt", label, desc,
                icons=["heating-tower", "ice-platform"],
                sim="craft", planet="aquilo", insert=[["heating-tower", "rocket-fuel", 20]], preheat=600, boot_mw=10, boot_ticks=3000, feeds=[["fluid", -308.5, -76.5, "crude-oil"]],
                pre_tiles=[(x + 0.5, y + 0.5, "ammoniacal-ocean") for x in range(-332, -317) for y in range(-100, -84)],
                may_idle={"cryogenic-plant": True, "?": True})
    return b


# ------------------------------------------------------------------ Schiffe: Weltraumwissenschaft groß, Promethium
def science_platform_big(label, desc=""):
    """Weltraumwissenschaft im Nauvis-Orbit mit 3 Montagen 3 (5x die kleine Plattform). Alles direkt am Hub."""
    from designs import science_platform
    b = BP(label, desc, icons=["space-platform-hub", "space-science-pack", "assembling-machine-3"])
    hub = b.add("space-platform-hub", 0, 0)
    for cx, rec in ((-3, "metallic-asteroid-crushing"), (-1, "carbonic-asteroid-crushing"), (3, "oxide-asteroid-crushing")):
        b.add("crusher", cx, -6.5, N, recipe=rec)
        b.add("inserter", cx - 0.5, -4.5, S); b.add("inserter", cx + 0.5, -4.5, N)
    b.add("gun-turret", 1, -6); b.add("inserter", 0.5, -4.5, S); b.add("medium-electric-pole", 1.5, -4.5)
    # Westen: Sammler, Magazine (nur solange < 20 im Hub), Turm
    b.add("asteroid-collector", -6.5, -2.5, W); b.add("inserter", -4.5, -2.5, W)
    b.add("assembling-machine-2", -6.5, 1.5, recipe="firearm-magazine")
    mag = b.add("inserter", -4.5, 0.5, E, control_behavior={"circuit_enabled": True,
                "circuit_condition": {"first_signal": {"type": "item", "name": "firearm-magazine"}, "constant": 20, "comparator": "<"}})
    b.wires.append([hub, 1, mag, 1])
    b.add("inserter", -4.5, 2.5, W)
    b.add("gun-turret", -6, 4); b.add("inserter", -4.5, 3.5, E)
    # Osten: Eisen-Ofen, Sammler, Turm
    b.add("electric-furnace", 6.5, -2.5)
    b.add("fast-inserter", 4.5, -3.5, W, use_filters=True, filters=[{"index": 1, "name": "iron-ore"}])
    b.add("fast-inserter", 4.5, -2.5, E)
    b.add("asteroid-collector", 6.5, 1.5, E); b.add("inserter", 4.5, 1.5, E)
    b.add("gun-turret", 6, 4); b.add("inserter", 4.5, 3.5, W)
    # Süden: 3 Montagen 3 für Weltraumwissenschaft
    for cx, i_in, i_out in ((-3.5, -3.5, -2.5), (-0.5, -1.5, 0.5), (2.5, 1.5, 2.5)):
        b.add("assembling-machine-3", cx, 6.5, recipe="space-science-pack")
        b.add("inserter", i_in, 4.5, N); b.add("inserter", i_out, 4.5, S)
    for px, py in ((-4.5, -4.5), (4.5, -4.5), (-4.5, 4.5), (4.5, 4.5), (-0.5, 4.5)):
        b.add("medium-electric-pole", px, py)
    xs = [-9.5, -6.5, -3.5, -0.5, 2.5, 5.5, 8.5]
    for rows, gap in (((-9.5, -13.5), -11.5), ((-17.5, -21.5), -19.5), ((9.5, 13.5), 11.5), ((17.5, 21.5), 19.5)):
        _platform_power(b, xs, rows, (-7.5, -0.5, 6.5), gap)
    b.fill_tiles("space-platform-foundation")
    b.autowire()
    b.sim = dict(platform=True, sim="hub", expect=["space-science-pack"], expect_made=["space-science-pack"],
                 hub_items=[("metallic-asteroid-chunk", 30), ("carbonic-asteroid-chunk", 30), ("oxide-asteroid-chunk", 30)])
    return b


def _fusion_wing(b, ox, oy):
    """Fusionsreaktor + 2 Generatoren + Kühlung; eine Montage leert Fluorketon-Fässer in den Kreislauf."""
    def a(name, x, y, *args, **kw):
        return b.add(name, x + ox, y + oy, *args, **kw)
    a("fusion-reactor", 0, 0)
    for gx in (0.5, -2.5):
        a("fusion-generator", gx, -5.5, N)
    a("pipe", 1.5, -8.5); a("pipe", -3.5, -8.5)
    for x in range(-4, 2):
        a("pipe", x + 0.5, -9.5)
    a("cryogenic-plant", -0.5, -12.5, N, recipe="fluoroketone-cooling")
    for x in range(-3, 4):
        a("pipe", x + 0.5, -15.5)
    for y in range(-15, -1):
        a("pipe", 3.5, y + 0.5)
    a("substation", 5, -6)
    # Fluorketon-Fässer leeren -> kalte Leitung
    a("assembling-machine-2", 5.5, -18.5, recipe="empty-fluoroketone-cold-barrel")
    for x in (5.5, 4.5, 3.5):
        a("pipe", x, -16.5)
    a("substation", 9, -18)      # Kisten gibt es auf Plattformen nicht: Fässer und Fusionszellen von Hand einlegen


def _promethium_wing(b, x0=-44.5, x1=-14.5, y0=-13.5, rows=15, hub_x=-5.5, hub_y=0.5):
    """Promethium-Speicher: Brocken stapeln nur bis 1 und der Hub hat 59 Plätze, deshalb ein Schlangenband
    (rows Reihen von x0 bis x1, Turbo-Band) als Lager. 3 Sammler im Westen holen nur Promethium; die letzte Reihe
    läuft bis zum Hub, ein Greifarm legt nach, sobald der Hub Platz hat (z. B. wenn er über Nauvis abwirft)."""
    T = "turbo-transport-belt"
    for k in range(rows):
        y = y0 + k
        east = k % 2 == 0
        xs = [x0 + i for i in range(int(x1 - x0) + 1)]
        last = k == rows - 1
        if last:
            xs = [x0 + i for i in range(int(hub_x - x0) + 1)]
        for x in xs:
            end = (x == x1 if east else x == x0) and not last
            b.add(T, x, y, S if end else (E if east else W))
    b.add("bulk-inserter", hub_x + 1, hub_y, W,           # Band -> Hub, nur bis 10 Brocken im Hub (Rest wartet auf dem Band)
          control_behavior={"circuit_enabled": True, "circuit_condition": {
              "first_signal": {"name": "promethium-asteroid-chunk"}, "constant": 10, "comparator": "<"}})
    for cy in (y0 + 1, y0 + 7, y0 + 13):                 # Sammler nur für Promethium, Greifarm aufs Band
        b.add("asteroid-collector", x0 - 3, cy, W, **{"chunk-filter": [{"index": 1, "name": "promethium-asteroid-chunk"}]})
        b.add("inserter", x0 - 1, cy, W)
    return rows * (int(x1 - x0) + 1)


def promethium_ship(label, desc=""):
    """Late: Schiff zum Zerschmetterten Planeten, gebaut auf dem Munitionsschiff (macht Panzerbrechende selbst).
    Vorne 3 Geschütztürme (Osten) und 3 Railguns (Westen); Railgun-Munition legt ein Filter-Greifarm aus dem Hub auf
    die zweite Spur des Turmbands. Promethium-Lager als Schlangenband im Westflügel, Fusionskraftwerk hinten links."""
    b = ammo_ship(label, desc, piercing=True)
    b.icons = ["railgun-turret", "space-platform-hub", "promethium-asteroid-chunk"]
    drop = {("gun-turret", None), ("inserter", -16.5), ("medium-electric-pole", -16.5), ("medium-electric-pole", -4.5, -1.5),
            ("solar-panel", -9.5, -0.5), ("solar-panel", -13.5, -0.5)}
    def gone(e):
        x, y = e["position"]["x"], e["position"]["y"]
        return (e["name"], None) in drop or (e["name"], y) in drop or (e["name"], y, x) in drop
    b.ents = [e for e in b.ents if not gone(e) and e["name"] not in ("constant-combinator", "decider-combinator")]       # Plattformen sind in 2.1 ein Stromnetz, Masten sind nicht nötig
    for i, e in enumerate(b.ents):
        e["entity_number"] = i + 1
        if e["name"] == "asteroid-collector":   # Sammler am Kern nur normale Brocken, sonst verstopft Promethium den Hub
            e["chunk-filter"] = [{"index": k + 1, "name": c + "-asteroid-chunk"} for k, c in enumerate(("metallic", "carbonic", "oxide"))]
    for tx in (2, 6, 10):
        b.add("gun-turret", tx, -18); b.add("inserter", tx - 0.5, -16.5, S)
    for tx in (-3.5, -7.5, -11.5):
        b.add("railgun-turret", tx, -19.5); b.add("inserter", tx, -16.5, S)
    b.add("fast-inserter", -1.5, -4.5, S, use_filters=True, filters=[{"index": 1, "name": "railgun-ammo"}])   # Hub -> Band
    for y in range(-6, -16, -1):
        b.add("transport-belt", -1.5, y + 0.5, N)      # seitlich aufs Turmband = eigene Spur
    _promethium_wing(b)
    _fusion_wing(b, -18, 41)
    b.tiles = {}
    b.fill_tiles("space-platform-foundation")
    b.wires = []
    b.autowire()
    _chunk_limit(b)
    b.sim.update(hub_items=[(c + "-asteroid-chunk", 10) for c in ("metallic", "carbonic", "oxide")] + [("railgun-ammo", 40)],
                 insert=[["fusion-reactor", "fusion-power-cell", 20], ["assembling-machine-2", "fluoroketone-cold-barrel", 20]],
                 feeds=[["belt", -44.5, -13.5, "promethium-asteroid-chunk", "promethium-asteroid-chunk"]],
                 expect=["promethium-asteroid-chunk"], turrets_min=4, boot_mw=15, boot_ticks=3000, fusion=True)
    return b


def promethium_science_platform(label, desc=""):
    """Promethium-Wissenschaft geht nur ohne Schwerkraft: Plattform über Nauvis. 2 Kryo-Anlagen nehmen Biter-Eier,
    Quantenprozessoren und Promethium-Brocken aus dem Hub und geben die Wissenschaft zurück. 2 Geschütztürme, Solar."""
    b = BP(label, desc, icons=["cryogenic-plant", "promethium-science-pack"])
    b.add("space-platform-hub", 0, 0)
    for cx, i_in, i_out in ((-2.5, -3.5, -1.5), (2.5, 1.5, 3.5)):
        b.add("cryogenic-plant", cx, -7.5, N, recipe="promethium-science-pack")
        b.add("bulk-inserter", i_in, -4.5, S)     # Hub -> Anlage
        b.add("bulk-inserter", i_out, -4.5, N)    # Anlage -> Hub
    for tx, ix, d in ((-6, -4.5, E), (6, 4.5, W)):
        b.add("gun-turret", tx, 0)
        b.add("inserter", ix, -0.5, d)            # Magazine aus dem Hub
    for bx in (-2, 2):     # Frachtbuchten: Brocken stapeln nur bis 1, 25 je Durchgang -> Hub allein (59 Plätze) reicht nicht
        for by in (6, 10):
            b.add("cargo-bay", bx, by)
    for k in range(8):
        for x in (-9.5, -6.5, -3.5, -0.5, 2.5, 5.5, 8.5):
            b.add("solar-panel", x, 14.5 + 3 * k)
    b.fill_tiles("space-platform-foundation")
    b.sim = dict(platform=True, sim="hub", expect=[], expect_made=["promethium-science-pack"], turrets_min=2,
                 hub_items=[("biter-egg", 40), ("quantum-processor", 10), ("promethium-asteroid-chunk", 75), ("firearm-magazine", 20)])
    return b


# ------------------------------------------------------------------ Rest: Fulgora, Vulcanus, Aquilo, Öl
def lightning_field(label, desc=""):
    """Fulgora: 4 Blitzsammler um ein Umspannwerk, Akkus als Puffer für die Blitzenergie."""
    b = BP(label, desc, icons=["lightning-collector", "accumulator"])
    b.add("substation", 0, 0)
    for x in (-6, 6):
        for y in (-6, 6):
            b.add("lightning-collector", x, y)
    for x in range(-7, 9, 2):
        for y in (-3, 3):
            b.add("accumulator", x, y)
    b.sim.update(power=True, planet="fulgora", real_planet=True)
    return b


def electrolyte_row(label, n, desc=""):
    """Fulgora: Elektrolyt in E-Magnet-Anlagen. Schweröl unten (y 9.5), Holmiumlösung oben (y 2.5), Stein aufs Band (y 1.5),
    Elektrolyt per Unterflurrohr ganz unten raus (y 11.5)."""
    b = BP(label, desc, icons=["electromagnetic-plant", "electrolyte"])
    L = 6 * n
    _belt(b, 1.5, 0, L, "turbo-transport-belt")
    for x in range(0, L):
        b.add("pipe", x + 0.5, 2.5)    # Holmiumlösung
        b.add("pipe", x + 0.5, 9.5)    # Schweröl
        b.add("pipe", x + 0.5, 11.5)   # Elektrolyt
    for k in range(n):
        cx = 6 * k + 3
        b.add("electromagnetic-plant", cx, 6, N, recipe="electrolyte")
        b.add("long-handed-inserter", cx - 1.5, 3.5, N)
        b.add(MP, cx + 1.5, 3.5)
        for y in (3.5, 4.5, 5.5):
            b.add("pipe", cx + 2.5, y)
        for y in (6.5, 7.5, 8.5):
            b.add("pipe", cx - 2.5, y)
        b.add("pipe-to-ground", cx + 0.5, 8.5, N); b.add("pipe-to-ground", cx + 0.5, 10.5, S)
        b.add(MP, cx + 1.5, 8.5)
    b.autowire()
    _feed(b, "belt", 0.5, 1.5, "stone", "stone")
    _feed(b, "fluid", 0.5, 2.5, "holmium-solution")
    _feed(b, "fluid", 0.5, 9.5, "heavy-oil")
    b.sim.update(power=True, sim="craft", out_fluid="electrolyte", planet="fulgora")
    return b




def coal_liquefaction(label, n, desc=""):
    """Kohleverflüssigung: Kohle per Band (y +5), Schweröl (y +4) und Dampf (y +8, Unterflur) unten rein,
    Schweröl/Leichtöl/Petroleum oben raus wie bei der Raffinerie. Etwas Schweröl zum Anfahren nötig, danach zurückführen."""
    b = BP(label, desc, icons=["oil-refinery", "coal"])
    cy = 10.5
    L = 6 * n
    for x in range(-1, L + 1):
        for y in (cy - 4, cy - 6, cy - 8, cy + 4, cy + 8):
            b.add("pipe", x + 0.5, y)
    _belt(b, cy + 5, 0, L + 1, "fast-transport-belt")
    for k in range(n):
        cx = 6 * k + 2.5
        b.add("oil-refinery", cx, cy, N, recipe="coal-liquefaction")
        b.add("pipe", cx - 2, cy - 3)
        b.add("pipe-to-ground", cx, cy - 3, S); b.add("pipe-to-ground", cx, cy - 5, N)
        b.add("pipe-to-ground", cx + 2, cy - 3, S); b.add("pipe-to-ground", cx + 2, cy - 7, N)
        b.add("pipe", cx - 1, cy + 3)                                                        # Schweröl
        b.add("long-handed-inserter", cx, cy + 3, S)                                         # Kohle
        b.add("pipe-to-ground", cx + 1, cy + 3, N); b.add("pipe-to-ground", cx + 1, cy + 7, S)  # Dampf
        b.add(MP, cx + 3, cy)
    b.autowire()
    _feed(b, "fluid", -0.5, cy + 4, "heavy-oil")
    _feed(b, "fluid", -0.5, cy + 8, "steam")
    _feed(b, "belt", 0.5, cy + 5, "coal", "coal")
    b.sim.update(power=True, sim="craft", out_fluid="light-oil")
    return b


def balancer_4_4(label, belt="fast-transport-belt", splitter="fast-splitter", ug1="fast-underground-belt", ug2="express-underground-belt", desc=""):
    """4-4-Balancer, 4 breit: Splitter, Tausch der mittleren Bänder, Splitter. Der Tausch geht ohne Kreuzung, weil zwei
    Unterflur-Stufen (die sich nicht verbinden) im selben Feld ineinander greifen."""
    b = BP(label, desc, icons=[splitter, belt])
    for x in range(4):
        b.add(belt, x + 0.5, 0.5, N)                       # Eingänge
    b.add(splitter, 1, -0.5, N); b.add(splitter, 3, -0.5, N)
    for y in range(6):
        b.add(belt, 0.5, -1.5 - y, N); b.add(belt, 3.5, -1.5 - y, N)
    # Spalte 1 (links Mitte) wandert nach rechts, Spalte 2 nach links
    b.add(belt, 1.5, -1.5, N); b.add(belt, 1.5, -2.5, E)
    b.add(belt, 1.5, -5.5, N); b.add(belt, 1.5, -6.5, N)
    b.add(ug1, 2.5, -1.5, N, type="input"); b.add(belt, 2.5, -2.5, N); b.add(ug2, 2.5, -3.5, N, type="input")
    b.add(ug1, 2.5, -4.5, N, type="output"); b.add(belt, 2.5, -5.5, W); b.add(ug2, 2.5, -6.5, N, type="output")
    b.add(splitter, 1, -7.5, N); b.add(splitter, 3, -7.5, N)
    for x in range(4):
        for y in range(10):
            b.add(belt, x + 0.5, -8.5 - y, N)               # Ausgänge
    b.sim = dict(sim="belts", sinks=[[j + 0.5, -17.5] for j in range(4)])
    b.variants = [("nur Eingang %d belegt" % (j + 1), dict(feeds=[["belt", j + 0.5, 0.5, "iron-plate", "iron-plate"]])) for j in (0, 3)]
    return b


def aquilo_heat(b):
    """Aquilo: Gebäude, Rohre, Bänder und Greifarme frieren ohne Wärme ein. Alle freien Felder der Blaupause mit
    Wärmeleitungen füllen, links eine durchgehende Spalte + Heizturm (Brennstoff per Brenner-Greifarm)."""
    occ = set()
    for e in b.ents:
        xr, yr = b.footprint(e)
        occ.update((x, y) for x in xr for y in yr)
    x0, x1 = min(x for x, _ in occ), max(x for x, _ in occ)
    y0, y1 = min(y for _, y in occ), max(y for _, y in occ)
    for x in range(x0 - 1, x1 + 2):          # mit Ring außen herum (Heizwirkung reicht nur 1 Feld)
        for y in range(y0 - 1, y1 + 2):
            if (x, y) not in occ:
                b.add("heat-pipe", x + 0.5, y + 0.5)
    ym = (y0 + y1) // 2
    b.add("heating-tower", x0 - 2.5, ym + 0.5)
    b.add("burner-inserter", x0 - 2.5, ym + 2.5, S)      # Brennstoff von unten (Band/Kiste) in den Heizturm
    b.sim.update(real_planet=True, preheat=300, insert=b.sim.get("insert", []) + [["heating-tower", "solid-fuel", 50]])
    b.desc = (b.desc + " " if b.desc else "") + "Aquilo: Wärmeleitungen in allen Lücken, Heizturm links – Festbrennstoff/Raketentreibstoff unter den Brenner-Greifarm legen (Band oder Kiste) oder die Leitungen an eine vorhandene Heizung anschließen."
    return b


def aquilo_row(label, machine, recipe, n, top_items=("", ""), top_ins=(), fluids=(), fluid_out=None, item_out=None, bottom_in=None,
               side_out=None, direction=N, icons=None, bottom_items=("", ""), top2_items=None, out_name=None, desc=""):
    """Aquilo-Raster: jede Band-/Rohrreihe liegt neben einer Wärmereihe (Heizwirkung reicht nur 1 Feld).
    Oben: Sammelrohre B (y -4.5) und A (y -2.5), Eingangsband (y .5, beide Spuren), Wärmereihe (y 1.5), Kante (y 2.5) mit
    langen Greifarmen (top_ins) und Unterflurrohren zu den Sammelrohren. Unten: Kante mit Greifarmen / Unterflurrohr,
    Ausgabeband (yb+1), Sammelrohr Ausgang (yb+5). Zwischen den Maschinen eine Wärmespalte; side_out: Rohrspalten links/rechts.
    fluids: [(Versatz, Flüssigkeit)] oben; fluid_out: Versatz unten; item_out: Versatz eines Greifarms unten (Maschine -> Band);
    bottom_in: Versatz eines Greifarms unten (Band -> Maschine, nimmt von der oberen Spur des Ausgabebands)."""
    m = SIZE[machine][0]
    side = 1 if side_out is not None else 0
    p = m + 1 + 2 * side
    yb = 3 + m + 0.5
    L = p * n + 1
    b = BP(label, desc, icons=icons or [machine, recipe])
    _belt(b, 0.5, 0, L, "turbo-transport-belt")
    if item_out is not None or bottom_in is not None:
        _belt(b, yb + 1, 0, L, "turbo-transport-belt")
    hdr = {0: -2.5, 1: -4.5}
    for j, (_, fl) in enumerate(fluids):
        for x in range(0, L):
            b.add("pipe", x + 0.5, hdr[j])
        _feed(b, "fluid", 0.5, hdr[j], fl)
    if fluid_out is not None or side_out is not None:
        for x in range(0, L):
            b.add("pipe", x + 0.5, yb + 5)
    for k in range(n):
        x0 = p * k + 1 + side                   # linke Kante der Maschine
        cx = x0 + m / 2
        b.add(machine, cx, 3 + m / 2, direction, **({"recipe": recipe} if machine != "electric-furnace" else {}))
        for o in top_ins:
            b.add("long-handed-inserter", cx + o, 2.5, N)
        if top2_items:   # zweites Band in der Wärmereihe: unterflur an den Feldern ohne Wärme, schneller Greifarm links
            b.add("fast-inserter", x0 + 0.5, 2.5, N)
            b.add("turbo-underground-belt", x0 + 0.5, 1.5, E, type="input"); b.add("turbo-underground-belt", x0 + m - 0.5, 1.5, E, type="output")
            for x in (x0 - 1.5, x0 - 0.5, x0 + m + 0.5):
                b.add("turbo-transport-belt", x, 1.5, E)
        for j, (o, _) in enumerate(fluids):
            b.add("pipe-to-ground", cx + o, 2.5, S); b.add("pipe-to-ground", cx + o, hdr[j] + 1, N)
        if fluid_out is not None:
            b.add("pipe-to-ground", cx + fluid_out, yb, N); b.add("pipe-to-ground", cx + fluid_out, yb + 4, S)
        if item_out is not None:
            b.add("fast-inserter", cx + item_out, yb, N)
        if bottom_in is not None:
            b.add("fast-inserter", cx + bottom_in, yb, S)
        if side_out is not None:   # Ausgang an der Seite: Rohrspalte bis zur unteren Kante, dann unterflur zum Sammelrohr
            sx = x0 - 0.5 if side_out < 0 else x0 + m + 0.5
            sy = 3 + m / 2 + (0.5 if side_out < 0 else -0.5)
            y = sy
            while y < yb:
                b.add("pipe", sx, y); y += 1
            b.add("pipe-to-ground", sx, yb, N); b.add("pipe-to-ground", sx, yb + 4, S)
        b.add(MP, p * k + 0.5, 2.5); b.add(MP, p * k + 0.5, yb)     # Wärmespalte links der Maschine: Masten oben/unten
    b.add(MP, p * n + 0.5, 2.5); b.add(MP, p * n + 0.5, yb)
    b.autowire()
    _feed(b, "belt", 0.5, 0.5, top_items[0], top_items[1])
    if any(bottom_items):
        _feed(b, "belt", 0.5, yb + 1, bottom_items[0], bottom_items[1])
    if top2_items:
        _feed(b, "belt", 0.5, 1.5, top2_items[0], top2_items[1])
    if out_name:
        b.sim["out_fluid"] = out_name
    b.sim.update(power=True, sim="craft", planet="aquilo")
    aquilo_heat(b)
    return b


def repo_ship(path, label, desc="", **sim):
    """Schiff aus dem Repo mit Plattform-Test: Asteroiden-Brocken und Munition in den Hub, dann müssen die Triebwerke
    Treibstoff bekommen und mindestens ein Turm Munition."""
    sim = dict(dict(turrets_min=1, slow_start=True, expect_made=["firearm-magazine"]), **sim)
    return repo_bp(path, label, desc, platform=True, sim="hub", expect=[], **sim,
                   hub_items=[("metallic-asteroid-chunk", 30), ("carbonic-asteroid-chunk", 30), ("oxide-asteroid-chunk", 30),
                              ("firearm-magazine", 200), ("piercing-rounds-magazine", 200), ("rocket", 100), ("explosive-rocket", 100)])


# ------------------------------------------------------------------ Matzes Schmelzen aus dem Sammelbuch (Server-Spiel-Blaupausen)
def matze(name, label, desc, ore, fuel=False, extra=None, fluids=(), product=None, icons=None, swap=(), may_idle=None):
    """Schmelze/Gießerei aus Blueprints/Sammelbuch/Schmelzen: Einspeisepunkte findet matze_feeds.heads().
    Öfen: Erz + etwas Kohle als Mischspur. Gießereien: eine Spur Erz, eine Kalzit (swap = Bänder mit umgekehrten Spuren).
    Flüssigkeiten kommen in die genannten Rohre."""
    import os
    from matze_feeds import heads
    path = f"Blueprints/Sammelbuch/Schmelzen/{name}.txt"
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    lane = [ore] * 6 + ["coal"] if fuel else ore   # Mischspur etwa nach Verbrauch: viel Erz, wenig Kohle
    feeds = [["belt", x, y, *(((extra, ore) if i in swap else (ore, extra)) if extra else (lane, lane))]
             for i, (x, y) in enumerate(heads(os.path.join(root, path)))] + [["fluid", x, y, f] for x, y, f in fluids]
    if product:   # Öfen: jede Schmelze muss Platten aufs Band bringen
        return repo_bp(path, label, desc, icons=icons, power_all=True, sim="smelter", product=product, feeds=feeds,
                       insert=[[f, "coal", 5] for f in ("stone-furnace", "steel-furnace")] if fuel else [], verbose=bool(os.environ.get("MATZE_DEBUG")))
    return repo_bp(path, label, desc, icons=icons, power_all=True, sim="craft", feeds=feeds, power_ok=["small-lamp"], may_idle=may_idle or {})   # Deko-Lampen hängen im Spiel am Nachbarmodul
