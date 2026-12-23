"""Öl, Chemie und Forschungsflaschen. Alles fließt nach Osten (rechts), Eingänge links.

Lanes: L = linke Spur (bei Ostfluss die nördliche), R = rechte Spur (südliche).
Greifarme legen immer auf die ferne Spur: von Norden auf ein Band = R, von Süden = L.
"""
from bp import BP, N, E, S, W

MP = "medium-electric-pole"


def _feed(b, kind, *a):
    b.sim.setdefault("feeds", []).append([kind, *a])


def _belt(b, y, x0, x1, belt):
    for x in range(x0, x1):
        b.add(belt, x + 0.5, y, E)


# ------------------------------------------------------------------ Montage-Reihen
def assembly(label, stages, A=("", ""), B=("", ""), C=("", ""), D=("", ""), machine="assembling-machine-2",
             belt="transport-belt", fast="fast-inserter", desc="", icons=None, product=None, planet=None):
    """Bis zu zwei Stufen. Bänder: A (y .5) B (1.5) | Stufe 1 | C (7.5) D (8.5) | Stufe 2 | E (14.5).
    stages = [ [ (rezept, ausgabe), ... ] , [ (rezept, "E"), ... ] ]
    ausgabe Stufe 1: "B" (oben auf B, Spur L), "C" (Spur R), "D" (Spur R). Stufe 2 nimmt aus C (lang) und D, gibt auf E."""
    b = BP(label, desc, icons=icons or [machine, product or stages[-1][-1][0]])
    s1 = stages[0]
    s2 = stages[1] if len(stages) > 1 else []
    n1, n2 = len(s1), len(s2)
    L = 3 * (n1 + n2) + 1
    _belt(b, 0.5, 0, L, belt); _belt(b, 1.5, 0, L, belt)
    need_cd = any(o in ("C", "D") for _, o in s1) or n2
    if need_cd:
        _belt(b, 7.5, 0, L, belt)
        if n2 or any(o == "D" for _, o in s1):
            _belt(b, 8.5, 0, L, belt)
    for k, (rec, out) in enumerate(s1):
        x = 3 * k
        b.add(machine, x + 1.5, 4.5, recipe=rec)
        b.add("long-handed-inserter", x + 0.5, 2.5, N)                 # A -> Maschine
        if out == "B":
            b.add(fast, x + 1.5, 2.5, S)                                 # Maschine -> B
        else:
            b.add(fast, x + 1.5, 2.5, N)                                 # B -> Maschine
            if out == "C":
                b.add(fast, x + 1.5, 6.5, N)                             # Maschine -> C
            elif out == "D":
                b.add("long-handed-inserter", x + 1.5, 6.5, N)           # Maschine -> D
        if k % 2 == 0:
            b.add(MP, x + 2.5, 2.5)
            if need_cd:
                b.add(MP, x + 2.5, 6.5)
    if n2:
        _belt(b, 14.5, 0, L, belt)
        for j, (rec, _) in enumerate(s2):
            x = 3 * (n1 + j)
            b.add(machine, x + 1.5, 11.5, recipe=rec)
            b.add("long-handed-inserter", x + 0.5, 9.5, N)               # C -> Maschine
            b.add(fast, x + 1.5, 9.5, N)                                 # D -> Maschine
            b.add(fast, x + 1.5, 13.5, N)                                # Maschine -> E
            if j % 2 == 0:
                b.add(MP, x + 2.5, 9.5); b.add(MP, x + 2.5, 13.5)
        # Masten unter Stufe 1 verbinden Stufe 2 mit dem Rest
    b.autowire()
    for y, lanes in ((0.5, A), (1.5, B), (7.5, C), (8.5, D)):
        if any(lanes):
            _feed(b, "belt", 0.5, y, lanes[0], lanes[1])
    b.sim.update(anchor=None, power=True, sim="craft", planet=planet)
    return b


def fluid_assembly(label, recipe, n, items=("", ""), fluid="", machine="assembling-machine-3", belt="fast-transport-belt",
                   desc="", icons=None, product=None, planet=None):
    """3x3-Montage mit Flüssigkeit: Ausgabeband y .5, Eingangsband y 1.5, Flüssigkeitsrohr unten (y 6.5)."""
    b = BP(label, desc, icons=icons or [machine, product or recipe])
    L = 3 * n + 1
    _belt(b, 0.5, 0, L, belt); _belt(b, 1.5, 0, L, belt)
    for k in range(n):
        x = 3 * k
        b.add(machine, x + 1.5, 4.5, S, recipe=recipe)
        b.add("fast-inserter", x + 0.5, 2.5, N)            # Eingang
        b.add("long-handed-inserter", x + 1.5, 2.5, S)     # Ausgabe über das Eingangsband
        if k % 2 == 0:
            b.add(MP, x + 2.5, 2.5)
    for x in range(0, L):
        b.add("pipe", x + 0.5, 6.5)
    b.autowire()
    _feed(b, "belt", 0.5, 1.5, items[0], items[1])
    _feed(b, "fluid", 0.5, 6.5, fluid)
    b.sim.update(power=True, sim="craft", planet=planet)
    return b


# ------------------------------------------------------------------ Chemiewerke
def chem_two_fluids(label, recipe, n, fluid_a, fluid_b, out_fluid=None, out_item=None, belt="fast-transport-belt", items=None, planet=None, desc=""):
    """Zwei Flüssigkeiten rein (A oben y 2.5, B ganz oben y 0.5 per Unterflurrohr), Ausgabe unten (Rohr y 8.5 oder Band)."""
    b = BP(label, desc, icons=["chemical-plant", out_item or out_fluid or recipe])
    L = 4 * n
    for x in range(-1, L):
        b.add("pipe", x + 0.5, 2.5)        # A
        b.add("pipe", x + 0.5, 0.5)        # B
    for k in range(n):
        cx = 4 * k + 1.5
        b.add("chemical-plant", cx, 5.5, N, recipe=recipe)
        b.add("pipe", cx - 1, 3.5)                       # A-Anschluss
        b.add("pipe-to-ground", cx + 1, 3.5, S)          # B-Anschluss ...
        b.add("pipe-to-ground", cx + 1, 1.5, N)          # ... unter A hindurch
        if out_fluid:
            b.add("pipe", cx - 1, 7.5)
        else:
            b.add("fast-inserter", cx, 7.5, N)
            if items:
                b.add("long-handed-inserter", cx - 1, 7.5, S)   # Band y 9.5 -> Werk
        if k % 2 == 0:
            b.add(MP, cx + 1, 7.5)
    if out_fluid:
        for x in range(0, L + 1):
            b.add("pipe", x + 0.5, 8.5)
    else:
        _belt(b, 8.5, 0, L + 1, belt)
        if items:
            _belt(b, 9.5, 0, L + 1, belt)
            _feed(b, "belt", 0.5, 9.5, items[0], items[1])
    b.autowire()
    _feed(b, "fluid", -0.5, 2.5, fluid_a)
    _feed(b, "fluid", -0.5, 0.5, fluid_b)
    b.sim.update(power=True, sim="craft", out_fluid=out_fluid, planet=planet)
    return b


def chem_items_fluid(label, recipe, n, fluid, items=("", ""), out_fluid=None, out_item=None, belt="fast-transport-belt", planet=None, desc=""):
    """Eine Flüssigkeit + Gegenstände. Mit Flüssigkeits-Ausgabe: Rohr oben (y 2.5) mit Stich, Band y .5, Ausgaberohr y 8.5.
    Mit Gegenstand-Ausgabe: Rohr oben durchgehend (y 3.5), unten Ausgabeband y 8.5 + Eingangsband y 9.5."""
    b = BP(label, desc, icons=["chemical-plant", out_item or out_fluid or recipe])
    L = 3 * n + 1
    if out_fluid:
        if any(items):
            _belt(b, 1.5, 0, L, belt)
        for x in range(-1, L):
            b.add("pipe", x + 0.5, 2.5)
            b.add("pipe", x + 0.5, 8.5)
        for k in range(n):
            cx = 3 * k + 1.5
            b.add("chemical-plant", cx, 5.5, N, recipe=recipe)
            b.add("pipe", cx - 1, 3.5)
            b.add("pipe", cx - 1, 7.5)
            if any(items):
                b.add("long-handed-inserter", cx, 3.5, N)
            if k % 2 == 0:
                b.add(MP, cx + 1, 3.5 if any(items) else 7.5)
        _feed(b, "fluid", -0.5, 2.5, fluid)
        if any(items):
            _feed(b, "belt", 0.5, 1.5, items[0], items[1])
    else:
        for x in range(-1, L):
            b.add("pipe", x + 0.5, 3.5)
        _belt(b, 8.5, 0, L, belt); _belt(b, 9.5, 0, L, belt)
        for k in range(n):
            cx = 3 * k + 1.5
            b.add("chemical-plant", cx, 5.5, N, recipe=recipe)
            b.add("long-handed-inserter", cx - 1, 7.5, S)   # Band y 9.5 -> Werk
            b.add("fast-inserter", cx, 7.5, N)              # Werk -> Band y 8.5
            if k % 2 == 0:
                b.add(MP, cx + 1, 7.5)
        _feed(b, "fluid", -0.5, 3.5, fluid)
        _feed(b, "belt", 0.5, 9.5, items[0], items[1])
    b.autowire()
    b.sim.update(power=True, sim="craft", out_fluid=out_fluid, planet=planet)
    return b


def refinery_block(label, n, desc=""):
    """Raffinerien (fortgeschrittene Ölverarbeitung). Unten: Wasser (y+4) und Rohöl (y+6, per Unterflur).
    Oben: Schweröl (y-4), Leichtöl (y-6), Petroleum (y-8), alle Richtung Osten."""
    b = BP(label, desc, icons=["oil-refinery", "petroleum-gas"])
    cy = 10.5
    L = 6 * n
    for x in range(-1, L + 1):
        for y in (cy - 4, cy - 6, cy - 8, cy + 4, cy + 6):
            b.add("pipe", x + 0.5, y)
    for k in range(n):
        cx = 6 * k + 2.5
        b.add("oil-refinery", cx, cy, N, recipe="advanced-oil-processing")
        b.add("pipe", cx - 2, cy - 3)                                   # Schweröl
        b.add("pipe-to-ground", cx, cy - 3, S); b.add("pipe-to-ground", cx, cy - 5, N)       # Leichtöl
        b.add("pipe-to-ground", cx + 2, cy - 3, S); b.add("pipe-to-ground", cx + 2, cy - 7, N)  # Petroleum
        b.add("pipe", cx - 1, cy + 3)                                   # Wasser
        b.add("pipe-to-ground", cx + 1, cy + 3, N); b.add("pipe-to-ground", cx + 1, cy + 5, S)  # Rohöl
        b.add(MP, cx + 3, cy)
    b.autowire()
    _feed(b, "fluid", -0.5, cy + 4, "water")
    _feed(b, "fluid", -0.5, cy + 6, "crude-oil")
    b.sim.update(power=True, sim="craft", out_fluid="petroleum-gas")
    return b


# ------------------------------------------------------------------ Space Age
def foundry_row(label, recipe, n, items=("", ""), fluid="", desc="", planet="vulcanus"):
    """Gießerei: Gegenstände rein + Flüssigkeit unten (y 8.5), Ausgabe-Gegenstand auf Band y .5."""
    b = BP(label, desc, icons=["foundry", recipe])
    L = 5 * n + 1
    _belt(b, 0.5, 0, L, "turbo-transport-belt"); _belt(b, 1.5, 0, L, "turbo-transport-belt")
    for k in range(n):
        x = 5 * k
        b.add("foundry", x + 2.5, 5.5, N, recipe=recipe)
        b.add("fast-inserter", x + 0.5, 2.5, N)
        b.add("long-handed-inserter", x + 1.5, 2.5, S)
        b.add(MP, x + 3.5, 2.5)
    for x in range(0, L):
        b.add("pipe", x + 0.5, 8.5)
    b.autowire()
    _feed(b, "belt", 0.5, 1.5, items[0], items[1])
    _feed(b, "fluid", 0.5, 8.5, fluid)
    b.sim.update(power=True, sim="craft", planet=planet)
    return b


def lava_foundry(label, metal, n, desc=""):
    """Vulcanus: Lava (Rohr unten y 8.5) + Kalzit (Band y 1.5, Spur R) -> geschmolzenes Metall (oben, Ausgang links)
    und Stein (auf dasselbe Band, Spur L)."""
    rec = f"molten-{metal}-from-lava"
    b = BP(label, desc, icons=["foundry", f"molten-{metal}"])
    L = 5 * n + 2
    _belt(b, 1.5, 0, L, "turbo-transport-belt")
    for k in range(n):
        x = 5 * k + 2
        b.add("foundry", x + 2.5, 5.5, N, recipe=rec)
        if k == 0:
            b.add("pipe", x + 0.5, 2.5); b.add("pipe", x - 0.5, 2.5); b.add("pipe", x - 1.5, 2.5)
        else:
            b.add("pipe-to-ground", x + 0.5, 2.5, E)
        b.add("pipe", x + 1.5, 2.5)
        b.add("pipe-to-ground", x + 2.5, 2.5, W) if k < n - 1 else None
        b.add("fast-inserter", x + 3.5, 2.5, N)      # Kalzit rein
        b.add("fast-inserter", x + 4.5, 2.5, S)      # Stein raus
    for k in range((L + 17) // 18):
        b.add("substation", 18 * k + 2, 0 - 0)
    for x in range(0, L):
        b.add("pipe", x + 0.5, 8.5)
    b.autowire()
    _feed(b, "belt", 0.5, 1.5, "", "calcite")
    _feed(b, "fluid", 0.5, 8.5, "lava")
    b.sim.update(power=True, sim="craft", out_fluid=f"molten-{metal}", planet="vulcanus")
    return b


def em_science(label, n, desc=""):
    b = BP(label, desc, icons=["electromagnetic-plant", "electromagnetic-science-pack"])
    L = 6 * n
    _belt(b, 1.5, 0, L, "turbo-transport-belt")
    _belt(b, 10.5, 0, L, "turbo-transport-belt")
    for x in range(0, L):
        b.add("pipe", x + 0.5, 2.5)   # Holmiumlösung
        b.add("pipe", x + 0.5, 9.5)   # Elektrolyt
    for k in range(n):
        cx = 6 * k + 3
        b.add("electromagnetic-plant", cx, 6, N, recipe="electromagnetic-science-pack")
        b.add("long-handed-inserter", cx - 1.5, 3.5, N)
        b.add(MP, cx + 1.5, 3.5)
        for y in (3.5, 4.5, 5.5):
            b.add("pipe", cx + 2.5, y)
        for y in (6.5, 7.5, 8.5):
            b.add("pipe", cx - 2.5, y)
        b.add("long-handed-inserter", cx - 0.5, 8.5, N)
        b.add(MP, cx + 1.5, 8.5)
    b.autowire()
    _feed(b, "belt", 0.5, 1.5, "supercapacitor", "accumulator")
    _feed(b, "fluid", 0.5, 2.5, "holmium-solution")
    _feed(b, "fluid", 0.5, 9.5, "electrolyte")
    b.sim.update(power=True, sim="craft", planet="fulgora")
    return b


def cryo_science(label, n, desc=""):
    b = BP(label, desc, icons=["cryogenic-plant", "cryogenic-science-pack"])
    L = 5 * n + 4
    _belt(b, 0.5, 0, L, "turbo-transport-belt"); _belt(b, 1.5, 0, L, "turbo-transport-belt")
    for k in range(n):
        x = 5 * k
        b.add("cryogenic-plant", x + 2.5, 5.5, N, recipe="cryogenic-science-pack")
        b.add("fast-inserter", x + 0.5, 2.5, N)
        if k == 0:
            b.add("pipe", x + 1.5, 2.5)
        else:
            b.add("pipe-to-ground", x + 1.5, 2.5, E)
        b.add("pipe", x + 2.5, 2.5)
        b.add("pipe-to-ground", x + 3.5, 2.5, W)
        b.add("long-handed-inserter", x + 4.5, 2.5, S)
    b.add("pipe-to-ground", 5 * n + 1.5, 2.5, E)
    b.add("pipe", 5 * n + 2.5, 2.5); b.add("pipe", 5 * n + 3.5, 2.5)
    for k in range((L + 17) // 18):
        b.add("substation", 18 * k + 2, -1)
    for x in range(-1, L):
        b.add("pipe", x + 0.5, 8.5)
    b.autowire()
    _feed(b, "belt", 0.5, 1.5, "ice", "lithium-plate")
    _feed(b, "fluid", -0.5, 8.5, "fluoroketone-cold")
    b.sim.update(power=True, sim="craft", planet="aquilo")
    return b
