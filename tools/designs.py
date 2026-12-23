"""Alle Blaupausen der Bücher Start / Mittel / Late."""
from bp import BP, Rail, N, E, S, W

# ------------------------------------------------------------------ Schmelzen
def smelter_column(label, furnace, n, ins="inserter", pole="small-electric-pole", lane1="coal", lane2="iron-ore",
                   product="iron-plate", belt="transport-belt", desc=""):
    """Eingangsband in der Mitte (Erz + Kohle), Öfen links/rechts, Ausgabebänder außen. Alles fließt nach Norden."""
    b = BP(label, desc, icons=[furnace, product])
    L = 2 * n
    for y in range(L):
        yc = -y - 0.5                       # nach Norden wachsen
        b.add(belt, 0.5, yc, N)   # Ausgabe links
        b.add(belt, 5.5, yc, N)   # Eingang Mitte
        b.add(belt, 10.5, yc, N)  # Ausgabe rechts
    for k in range(n):
        top = -2 * k - 2                    # obere Kante des Ofens
        fy = top + 1
        b.add(furnace, 3, fy); b.add(furnace, 8, fy)
        iy = top + 0.5                      # obere Ofenreihe: Greifarme
        b.add(ins, 1.5, iy, E)    # aus Ofen -> Band links
        b.add(ins, 4.5, iy, E)    # Band Mitte -> Ofen links
        b.add(ins, 6.5, iy, W)    # Band Mitte -> Ofen rechts
        b.add(ins, 9.5, iy, W)    # aus Ofen -> Band rechts
        py = top + 1.5
        if pole == "small-electric-pole":
            if k % 2 == 0 or k == n - 1:
                for px in (1.5, 4.5, 6.5, 9.5):
                    b.add(pole, px, py)
        else:
            if k % 3 == 0 or k == n - 1:
                b.add(pole, 1.5, py); b.add(pole, 9.5, py)
    _smelter_head(b, belt)
    b.autowire()
    b.sim = dict(power=True, sim="smelter", product=product,
                 feeds=[["belt", 0.5, 2.5, lane1, lane1], ["belt", 0.5, 5.5, lane2, lane2]])
    b.test_bp = _tiled(b, 2, 11)   # Test: zwei Schmelzen nebeneinander, Querbänder laufen durch
    b.test_bp.sim = b.sim
    return b


def _smelter_head(b, belt):
    """Kopf unter der Schmelze (11 breit): Kohle-Querband y=2.5, Erz-Querband y=5.5, beide nach Osten und
    durchgehend, damit die nächste Schmelze rechts anschließt. Je ein Splitter zweigt ab; Kohle kommt von
    Westen, Erz von Osten seitlich auf das Mittelband -> je eine Spur."""
    tier = belt.replace("transport-belt", "")
    spl, ug = tier + "splitter", tier + "underground-belt"
    for x in range(11):
        if x != 2: b.add(belt, x + 0.5, 2.5, E)   # Kohle
        if x != 6: b.add(belt, x + 0.5, 5.5, E)   # Erz
    b.add(spl, 2.5, 2, E); b.add(belt, 3.5, 1.5, N); b.add(belt, 3.5, 0.5, E); b.add(belt, 4.5, 0.5, E)
    b.add(spl, 6.5, 5, E); b.add(belt, 7.5, 4.5, N)
    b.add(ug, 7.5, 3.5, N, type="input"); b.add(ug, 7.5, 1.5, N, type="output")   # unter dem Kohleband durch
    b.add(belt, 7.5, 0.5, W); b.add(belt, 6.5, 0.5, W)
    b.add(belt, 5.5, 0.5, N)                       # Seitlich beladen: links Kohle, rechts Erz


def _tiled(b, k, dx):
    t = BP(b.label, b.desc, icons=b.icons)
    for i in range(k):
        for e in b.ents:
            kw = {a: v for a, v in e.items() if a not in ("entity_number", "name", "position", "direction")}
            t.add(e["name"], e["position"]["x"] + i * dx, e["position"]["y"], e.get("direction", 0), **kw)
    t.autowire()
    return t


def electric_smelter(label, n, desc=""):
    """Elektroöfen mit Beacons: oben/unten je eine Ofenreihe, drei Bänder in der Mitte (Ausgabe, Eingang, Ausgabe)."""
    b = BP(label, desc, icons=["electric-furnace", "beacon"])
    W_ = 3 * n
    mods_f = [{"id": {"name": "productivity-module-2"}, "items": {"in_inventory": [{"inventory": 4, "stack": 0}, {"inventory": 4, "stack": 1}]}}]
    mods_b = [{"id": {"name": "speed-module-2"}, "items": {"in_inventory": [{"inventory": 1, "stack": 0}, {"inventory": 1, "stack": 1}]}}]
    for x in range(W_):
        xc = x + 0.5
        b.add("express-transport-belt", xc, 7.5, E)   # Ausgabe oben
        b.add("express-transport-belt", xc, 8.5, E)   # Eingang
        b.add("express-transport-belt", xc, 9.5, E)   # Ausgabe unten
    for k in range(n):
        cx = 3 * k + 1.5
        b.add("electric-furnace", cx, 4.5, items=mods_f)
        b.add("electric-furnace", cx, 12.5, items=mods_f)
        b.add("long-handed-inserter", cx - 1, 6.5, S)   # Eingang (y 8.5) -> Ofen oben
        b.add("fast-inserter", cx, 6.5, N)              # Ofen oben -> Ausgabe y 7.5
        b.add("long-handed-inserter", cx - 1, 10.5, N)  # Eingang -> Ofen unten
        b.add("fast-inserter", cx, 10.5, S)             # Ofen unten -> Ausgabe y 9.5
    # Beacon-Reihen, alle 6 Öfen ein Umspannwerk statt eines Beacons
    for row_y, sub_y in ((1.5, 2), (15.5, 15)):
        b.add("substation", -1, sub_y)
        k = 0
        while 3 * k < W_:
            if k % 6 == 3:
                b.add("substation", 3 * k + 1, sub_y)
            else:
                b.add("beacon", 3 * k + 1.5, row_y, items=mods_b)
            k += 1
    b.autowire()
    b.sim = dict(anchor=("electric-furnace", 1.5, 4.5), power=True, sim="smelter", in_x=0.5, in_y=8.5,
                 lane1="iron-ore", lane2="iron-ore", product="iron-plate", in_row=True)
    return b

# ------------------------------------------------------------------ Bergbau
def mining_field(label, n_pairs_rows, pole="small-electric-pole", belt="transport-belt", ore="iron-ore", desc=""):
    """Zwei Bohrer-Spalten, Band in der Mitte (fließt nach Norden). Nach je 2 Bohrerreihen eine Lücke für Masten."""
    b = BP(label, desc, icons=["electric-mining-drill", ore])
    y = 0.0
    rows = []
    for blk in range(n_pairs_rows):
        for r in range(2):
            rows.append(y - 1.5)
            y -= 3
        if blk < n_pairs_rows - 1:
            b.add(pole, -1.5, y - 0.5); b.add(pole, 2.5, y - 0.5)
            y -= 1
    for cy in rows:
        b.add("electric-mining-drill", -1.5, cy, E)
        b.add("electric-mining-drill", 2.5, cy, W)
    for t in range(int(-y)):
        b.add(belt, 0.5, -t - 0.5, N)
    # Masten ganz oben und unten
    b.add(pole, -1.5, 0.5); b.add(pole, 2.5, 0.5)
    b.add(pole, -1.5, y - 0.5); b.add(pole, 2.5, y - 0.5)
    b.autowire()
    b.sim = dict(anchor=("electric-mining-drill", -1.5, -1.5), power=True, sim="mine", product=ore,
                 ore=(-4, int(y) - 1, 5, 1, ore))
    return b


def big_mining_field(label, rows, ore="iron-ore", desc=""):
    """Große Bergbaubohrer (Vulcanus-Technik) beidseitig an einem Turbo-Band, Umspannwerke."""
    b = BP(label, desc, icons=["big-mining-drill", ore])
    # 5x5, Ausgabe ca. 2.85 vor der Mitte (vom Spiel gemessen siehe Test)
    y = 0.0
    for r in range(rows):
        cy = y - 2.5
        b.add("big-mining-drill", -2.5, cy, E)
        b.add("big-mining-drill", 3.5, cy, W)
        y -= 5
        if r % 3 == 2 and r < rows - 1:
            y -= 2
            b.add("substation", -2, y + 1); b.add("substation", 4, y + 1)
    b.add("substation", -2, 1); b.add("substation", 4, 1)
    b.add("substation", -2, y - 1); b.add("substation", 4, y - 1)
    for t in range(int(-y)):
        b.add("turbo-transport-belt", 0.5, -t - 0.5, N)
    b.autowire()
    b.sim = dict(anchor=("big-mining-drill", -2.5, -2.5), power=True, sim="mine", product=ore, ore=(-6, int(y) - 2, 7, 2, ore))
    return b

# ------------------------------------------------------------------ Strom
def steam_power(label, boilers=10, desc=""):
    b = BP(label, desc, icons=["boiler", "steam-engine"])
    by = 0  # Kessel-Mitte y (2 hoch: Felder -1..1)
    x0 = 0.5
    b.add("offshore-pump", x0 - 3, by + 0.5, W)
    b.add("pipe", x0 - 2, by + 0.5)
    for i in range(boilers):
        bx = x0 + 4 * i
        b.add("boiler", bx, by, N)
        b.add("steam-engine", bx, by - 3.5, N)
        b.add("steam-engine", bx, by - 8.5, N)
        if i < boilers - 1:
            b.add("pipe", bx + 2, by + 0.5)
            b.add("small-electric-pole", bx + 2, by - 3.5)
            b.add("small-electric-pole", bx + 2, by - 8.5)
        b.add("burner-inserter", bx, by + 1.5, S)
    for x in range(-1, 4 * boilers):
        b.add("transport-belt", x + 0.5, by + 2.5, E)
    b.autowire()
    water = [(x + 0.5, y + 0.5, "water") for x in range(-12, -3) for y in range(-5, 6)]
    b.sim = dict(anchor=("boiler", x0, by), sim="steam", pre_tiles=water, fuel_belt=True)
    return b

# ------------------------------------------------------------------ Züge
def double_track(label, length=32, pole="big-electric-pole", desc=""):
    """Zweigleisig, Rechtsverkehr: Ostgleis (x=5) nach Norden, Westgleis (x=1) nach Süden."""
    b = BP(label, desc, icons=["rail", "rail-signal"])
    Rail(b, 5, 0, 0).straight(length)
    Rail(b, 1, -length, 2).straight(length)
    b.add("rail-signal", 6.5, -length + 1.5, S)    # für nordwärts fahrende Züge
    b.add("rail-signal", -0.5, -1.5, N)            # für südwärts fahrende Züge
    b.add(pole, 3, -length // 2)
    b.sim = dict(anchor=("rail-signal", 6.5, -length + 1.5))
    return b


def double_curve(label, desc=""):
    b = BP(label, desc, icons=["rail", "rail-signal"])
    # Innen (Ostgleis, nordwärts) biegt rechts ab, außen (Westgleis) 4 Felder später
    r = Rail(b, 5, 0, 0).straight(4).turn(True).straight(4)
    o = Rail(b, 1, 0, 0).straight(8).turn(True).straight(8)
    # Außen-Gleis wird von Zügen in Gegenrichtung befahren – Geometrie ist symmetrisch
    b.add("big-electric-pole", 3, 2)
    b.sim = dict(anchor=("big-electric-pole", 3, 2))
    # Testfahrt: je ein Zug durch die Innen- und die Außenkurve
    b.variants = [("Züge fahren", dict(drives=[dict(x=5, y=0, h=0, ox=22, oy=-17, oh=1), dict(x=22, y=-21, h=3, ox=1, oy=0, oh=2)]))]
    return b


def station(label, cars, locos=1, loading=True, ins="inserter", chest="steel-chest", belt="transport-belt",
            pole="medium-electric-pole", name=None, desc=""):
    """Endbahnhof mit Wendeschleife am Ende einer zweigleisigen Strecke (Ostgleis x=5 rein, Westgleis x=1 raus).
    Der Zug hält auf dem Westgleis (fährt nach Süden), Kisten/Greifarme liegen westlich davon."""
    st_name = name or label
    b = BP(label, desc, icons=["train-stop", chest, "cargo-wagon"])
    E_ = 5
    total = 7 * (cars + locos)
    H = max(10, total - 24)
    H += H % 2
    # Stumpf (2 Schienen) unten auf beiden Gleisen, damit der Bahnhof an die Strecke passt
    Rail(b, E_, 4, 0).straight(4)
    Rail(b, E_ - 4, 0, 2).straight(4)
    r = Rail(b, E_, 0, 0)
    r.turn(True).turn(False).straight(H).turn(False).straight(4).turn(False).straight(26 + H)
    # Signale: Einfahrt (Ostgleis, nordwärts) und Ausfahrt (Westgleis, südwärts)
    b.add("rail-signal", E_ + 1.5, 1.5, S)
    b.add("rail-chain-signal", E_ - 4 - 1.5, 1.5, N)
    # Haltestelle: Zug fährt nach Süden auf x=1, Halt bei y=-2
    rx, sy = E_ - 4, -3
    b.add("train-stop", rx - 2, sy, S, station=st_name, manual_trains_limit=1)
    # Waggons: Mitte bei sy - 3 - 7k (k=0 Lok)
    xi, xc, xi2, xb = rx - 1.5, rx - 2.5, rx - 3.5, rx - 4.5
    first_car = locos
    poles = set()
    for k in range(first_car, first_car + cars):
        c = sy - 3 - 7 * k
        for j in range(6):
            yy = c - 2.5 + j
            if loading:
                b.add(ins, xi, yy, W)      # Kiste -> Wagen
                b.add(chest, xc, yy)
                b.add(ins, xi2, yy, W)     # Band -> Kiste
            else:
                b.add(ins, xi, yy, E)      # Wagen -> Kiste
                b.add(chest, xc, yy)
                b.add(ins, xi2, yy, E)     # Kiste -> Band
        poles.add(c + 3.5); poles.add(c - 3.5)
    for py in sorted(poles):
        b.add(pole, xi, py)
        b.add(pole, xi2, py) if pole == "small-electric-pole" else None
    top = min(poles) - 0.5
    bot = max(poles) + 0.5
    yy = bot
    while yy > top:
        b.add(belt, xb, yy - 0.5, N if loading else S)
        yy -= 1
    b.autowire()
    b.sim = dict(anchor=("train-stop", rx - 2, sy), power=True,
                 train=dict(x=E_, y=4, cars=cars, locos=locos, station=st_name),
                 load=loading, unload=not loading)
    return b


# ------------------------------------------------------------------ Raumschiffe
def _platform_power(b, x_range, y_rows, pole_xs, gap_y):
    for cy in y_rows:
        for cx in x_range:
            b.add("solar-panel", cx, cy)
    for px in pole_xs:
        b.add("medium-electric-pole", px, gap_y)


def science_platform(label, desc=""):
    b = BP(label, desc, icons=["space-platform-hub", "space-science-pack"])
    hub = b.add("space-platform-hub", 0, 0, control_behavior={"read_contents": True})
    # Norden: Brecher (2x3), Geschützturm
    for cx, rec in ((-3, "metallic-asteroid-crushing"), (-1, "carbonic-asteroid-crushing"), (3, "oxide-asteroid-crushing")):
        b.add("crusher", cx, -6.5, N, recipe=rec)
        b.add("inserter", cx - 0.5, -4.5, S)   # Hub -> Brecher
        b.add("inserter", cx + 0.5, -4.5, N)   # Brecher -> Hub
    b.add("gun-turret", 1, -6)
    b.add("inserter", 0.5, -4.5, S)
    b.add("medium-electric-pole", 1.5, -4.5)
    # Süden: Elektroofen, Montage (Weltraumwissenschaft), Geschützturm
    b.add("electric-furnace", -2.5, 6.5)
    b.add("inserter", -3.5, 4.5, N); b.add("inserter", -1.5, 4.5, S)
    b.add("assembling-machine-2", 0.5, 6.5, recipe="space-science-pack")
    b.add("inserter", -0.5, 4.5, N); b.add("inserter", 1.5, 4.5, S)
    b.add("gun-turret", 3, 6)
    b.add("inserter", 2.5, 4.5, N)
    b.add("medium-electric-pole", 0.5, 4.5)
    # Westen/Osten: Asteroidensammler, Munitionsmontage
    b.add("asteroid-collector", -6.5, -2.5, W); b.add("inserter", -4.5, -2.5, W)
    b.add("assembling-machine-2", -6.5, 1.5, recipe="firearm-magazine")
    mag = b.add("inserter", -4.5, 0.5, E, control_behavior={"circuit_enabled": True,
                "circuit_condition": {"first_signal": {"type": "item", "name": "firearm-magazine"}, "constant": 20, "comparator": "<"}})
    b.wires.append([hub, 1, mag, 1])   # rotes Kabel: nur Eisen nachlegen, solange < 20 Magazine im Hub
    b.add("inserter", -4.5, 2.5, W)
    b.add("asteroid-collector", 6.5, -2.5, E); b.add("inserter", 4.5, -2.5, E)
    b.add("asteroid-collector", 6.5, 1.5, E); b.add("inserter", 4.5, 1.5, E)
    for px, py in ((-4.5, -4.5), (4.5, -4.5), (-4.5, 4.5), (4.5, 4.5)):
        b.add("medium-electric-pole", px, py)
    xs = [-9.5, -6.5, -3.5, -0.5, 2.5, 5.5, 8.5]
    _platform_power(b, xs, (-9.5, -13.5), (-7.5, -0.5, 6.5), -11.5)
    _platform_power(b, xs, (9.5, 13.5), (-7.5, -0.5, 6.5), 11.5)
    b.fill_tiles("space-platform-foundation")
    b.autowire()
    b.sim = dict(anchor=("electric-furnace", -2.5, 6.5), platform=True, sim="hub",
                 hub_items=[("metallic-asteroid-chunk", 15), ("carbonic-asteroid-chunk", 15), ("oxide-asteroid-chunk", 15)],
                 expect=["space-science-pack"])
    return b


def _chunk_limit(b, n=10, x=-7, y=-0.5):
    """Brocken stapeln nur bis 1: ohne Grenze stopft der Sammler den Hub voll und für Munition ist kein Platz mehr.
    Konstante (-n je Sorte) + Hub-Inhalt -> Entscheider "jedes < 0 -> jedes = 1" -> Sammler setzt daraus seine Filter."""
    hub = next(e for e in b.ents if e["name"] == "space-platform-hub")
    hub.setdefault("control_behavior", {})["read_contents"] = True
    cols = [e for e in b.ents if e["name"] == "asteroid-collector" and "promethium" not in str(e.get("chunk-filter"))]
    for col in cols:
        col["control_behavior"] = {"circuit_set_filters": True}
    chunks = [c + "-asteroid-chunk" for c in ("metallic", "carbonic", "oxide")]
    k = b.add("constant-combinator", x + 1.5, y, control_behavior={"sections": {"sections": [{"index": 1, "filters": [
        {"index": i + 1, "name": c, "quality": "normal", "comparator": "=", "count": -n} for i, c in enumerate(chunks)]}]}})
    each = {"type": "virtual", "name": "signal-each"}
    d = b.add("decider-combinator", x, y, E, control_behavior={"decider_conditions": {
        "conditions": [{"first_signal": each, "constant": 0, "comparator": "<"}],
        "outputs": [{"signal": each, "copy_count_from_input": False}]}})
    b.wires += [[hub["entity_number"], 1, d, 1], [k, 1, d, 1]] + [[d, 3, c["entity_number"], 1] for c in cols]
    for e in b.ents:     # Greifarme mit Schaltbedingung (Promethium-Lager) an den Hub hängen
        if e.get("control_behavior", {}).get("circuit_enabled"):
            b.wires.append([hub["entity_number"], 1, e["entity_number"], 1])


def transport_ship(label, rockets=False, desc="", turrets=None, ammo=("firearm-magazine", "piercing-rounds-magazine"), ammo2=None, poles=(-8.5, -0.5, 8.5)):
    """Transportschiff mit 2 Triebwerken, Treibstoff/Oxidator aus Asteroiden, Türme vorne an einem Munitionsband.
    Hub-zentriert: alle Maschinen nehmen/geben direkt am Hub."""
    b = BP(label, desc, icons=["thruster", "space-platform-hub"] + (["rocket-turret"] if rockets else ["gun-turret"]))
    hub = b.add("space-platform-hub", 0, 0)
    P, G = "pipe", "pipe-to-ground"
    # --- Norden: Brecher, Eisschmelze (Chemiewerk), Wasser unter dem Hub durch
    b.add("crusher", -3, -6.5, N, recipe="metallic-asteroid-crushing")
    b.add("inserter", -3.5, -4.5, S); b.add("inserter", -2.5, -4.5, N)
    b.add("medium-electric-pole", -1.5, -4.5)
    b.add("chemical-plant", 0.5, -6.5, N, recipe="ice-melting")
    b.add("inserter", 0.5, -4.5, S)
    b.add(G, -0.5, -4.5, N)          # Wasser rein (von der Eisschmelze), unterirdisch nach Süden
    b.add("crusher", 3, -6.5, N, recipe="carbonic-asteroid-crushing")
    b.add("inserter", 2.5, -4.5, S); b.add("inserter", 3.5, -4.5, N)
    # --- Westen: Sammler, Oxid-Brecher (quer)
    b.add("asteroid-collector", -6.5, -2.5, W); b.add("inserter", -4.5, -2.5, W)
    b.add("crusher", -6.5, 2, E, recipe="oxide-asteroid-crushing")
    b.add("inserter", -4.5, 1.5, E); b.add("inserter", -4.5, 2.5, W)
    # --- Osten: Sammler, Munition aufs Band (Filter-Greifarm)
    b.add("asteroid-collector", 6.5, -2.5, E); b.add("inserter", 4.5, -2.5, E)
    b.add("fast-inserter", 4.5, 1.5, W, use_filters=True, filters=[{"index": i + 1, "name": n} for i, n in enumerate(ammo)])
    if rockets and not ammo2:
        ammo2 = ("rocket", "explosive-rocket")
    if ammo2:  # zweite Munition auf die andere Bandspur (Seiteneinspeisung), damit nichts verstopft
        b.add("fast-inserter", 4.5, 0.5, W, use_filters=True, filters=[{"index": i + 1, "name": n} for i, n in enumerate(ammo2)])
        b.add("transport-belt", 5.5, 0.5, E)
        b.add("transport-belt", 6.5, 0.5, S)   # echte Seiteneinspeisung in (6.5, 1.5)
    for x in range(5, 13):
        b.add("transport-belt", x + 0.5, 1.5, E)
    for y in range(1, -16, -1):
        b.add("transport-belt", 13.5, y + 0.5, N)
    b.add("transport-belt", 13.5, -15.5, W)
    for x in range(12, -13, -1):
        b.add("transport-belt", x + 0.5, -15.5, W)
    # Türme vorne
    if turrets:
        pass
    elif rockets:
        turrets = [("gun-turret", -10, -18), ("rocket-turret", -6.5, -18.5), ("gun-turret", -2, -18),
                   ("rocket-turret", 1.5, -18.5), ("gun-turret", 6, -18), ("rocket-turret", 10.5, -18.5)]
    else:
        turrets = [("gun-turret", x, -18) for x in (-10, -6, -2, 2, 6, 10)]
    for name, tx, ty in turrets:
        b.add(name, tx, ty)
        b.add("inserter", tx - 0.5 if name == "gun-turret" else tx, -16.5, S)
    for px in poles:
        b.add("medium-electric-pole", px, -16.5)
    # --- Süden: Treibstoff (links, Eingang Osten) / Oxidator (rechts, Eingang Westen)
    b.add("chemical-plant", -2.5, 6.5, E, recipe="thruster-fuel"); b.add("inserter", -2.5, 4.5, N)
    b.add("chemical-plant", 2.5, 6.5, W, recipe="thruster-oxidizer"); b.add("inserter", 2.5, 4.5, N)
    b.add(G, -0.5, 4.5, S)           # Wasser raus
    for y in (5.5, 6.5, 7.5):
        b.add(P, -0.5, y); b.add(P, 0.5, y)
    # Treibstoff: Spalte -4.5 runter, Sammelleitung y=10.5, Stichleitungen zu den Westseiten der Triebwerke
    for y in range(5, 11):
        b.add(P, -4.5, y + 0.5)
    for x in (-5.5, -3.5, -2.5, -1.5, -0.5, 0.5, 1.5):
        b.add(P, x, 10.5)
    for y in (11.5, 12.5, 13.5):
        b.add(P, -5.5, y); b.add(P, 1.5, y)
    # Oxidator: Spalte 4.5 runter, Sammelleitung y=12.5 (unterirdisch über die Treibstoff-Stichleitung), Stich an Ostseiten
    for y in range(5, 13):
        b.add(P, 4.5, y + 0.5)
    b.add(P, -0.5, 12.5); b.add(P, -0.5, 13.5)
    b.add(G, 0.5, 12.5, W); b.add(G, 2.5, 12.5, E)
    for x in (3.5, 5.5, 6.5):
        b.add(P, x, 12.5)
    b.add(P, 6.5, 13.5)
    b.add("thruster", -3, 15.5, N); b.add("thruster", 4, 15.5, N)
    # --- Strom
    for px, py in ((-4.5, -4.5), (4.5, -4.5), (-4.5, 4.5), (4.5, 4.5)):
        b.add("medium-electric-pole", px, py)
    xs = [-9.5, -6.5, -3.5, -0.5, 2.5, 5.5, 8.5]
    _platform_power(b, xs, (-9.5, -13.5), (-7.5, -0.5, 6.5), -11.5)
    for side_xs, px in (((-7.5, -10.5, -13.5), -10.5), ((8.5, 11.5, 14.5), 11.5)):
        _platform_power(b, side_xs, (6.5, 10.5), (px,), 8.5)
        _platform_power(b, side_xs, (13.5, 17.5), (px,), 15.5)
    b.fill_tiles("space-platform-foundation")
    b.autowire()
    _chunk_limit(b)
    items = [("metallic-asteroid-chunk", 15), ("carbonic-asteroid-chunk", 15), ("oxide-asteroid-chunk", 15), ("firearm-magazine", 200)]
    if rockets:
        items.append(("rocket", 100))
    b.sim = dict(platform=True, sim="hub", hub_items=items, expect=[])
    return b


def solar_block(label, desc=""):
    """18x18-Block: Umspannwerk in der Mitte, 24 Solarpanels, 26 Akkus (Verhältnis ~0,84 für Nauvis-Nächte).
    Lückenlos aneinanderreihbar, Umspannwerke verbinden sich automatisch (Abstand 18)."""
    b = BP(label, desc, icons=["solar-panel", "accumulator"])
    for py in (1.5, 4.5, 13.5, 16.5):
        for k in range(6):
            b.add("solar-panel", 3 * k + 1.5, py)
    for ay in (7, 9, 11):
        for k in range(9):
            ax = 2 * k + 1
            if ay == 9 and ax == 9:
                b.add("substation", 9, 9)
            else:
                b.add("accumulator", ax, ay)
    b.sim = dict(sim="solar")
    return b
