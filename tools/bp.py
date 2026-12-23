"""Kleine Blueprint-Bibliothek für Factorio 2.x (Space Age)."""
import base64, json, math, zlib

N, E, S, W = 0, 4, 8, 12
VERSION = 562949958205440  # 2.1.28 als Blueprint-Version (major<<48 | minor<<32 | patch<<16)
VERSION = (2 << 48) | (1 << 32) | (28 << 16)

POLE_REACH = {"small-electric-pole": 7.5, "medium-electric-pole": 9, "big-electric-pole": 32, "substation": 18}
SIZE = {"stone-furnace": (2, 2), "steel-furnace": (2, 2), "electric-furnace": (3, 3), "electric-mining-drill": (3, 3),
        "big-mining-drill": (5, 5), "space-platform-hub": (8, 8), "crusher": (2, 3), "asteroid-collector": (3, 3),
        "gun-turret": (2, 2), "rocket-turret": (3, 3), "railgun-turret": (3, 5), "solar-panel": (3, 3), "accumulator": (2, 2),
        "assembling-machine-2": (3, 3), "fusion-reactor": (6, 6), "fusion-generator": (3, 5), "cryogenic-plant": (5, 5), "oil-refinery": (5, 5), "lightning-collector": (2, 2), "heating-tower": (3, 3), "agricultural-tower": (3, 3), "biochamber": (3, 3), "roboport": (4, 4), "steel-chest": (1, 1), "assembling-machine-3": (3, 3), "chemical-plant": (3, 3), "thruster": (4, 5),
        "cargo-bay": (4, 4), "foundry": (5, 5), "substation": (2, 2), "big-electric-pole": (2, 2), "beacon": (3, 3),
        "boiler": (3, 2), "steam-engine": (3, 5), "storage-tank": (3, 3), "recycler": (2, 4), "electromagnetic-plant": (4, 4)}
ROLLING = {"locomotive", "cargo-wagon", "fluid-wagon"}


class BP:
    def __init__(self, label, desc="", icons=()):
        self.label, self.desc, self.icons = label, desc, list(icons)
        self.ents, self.tiles, self.wires = [], {}, []
        self.sim = {}

    def add(self, name, x, y, d=0, **kw):
        e = {"entity_number": len(self.ents) + 1, "name": name, "position": {"x": x, "y": y}}
        if name in ROLLING:
            e["orientation"] = d / 16
        elif d:
            e["direction"] = d
        e.update(kw)
        self.ents.append(e)
        return e["entity_number"]

    def tile(self, name, x, y):
        self.tiles[(x, y)] = name

    def footprint(self, e):
        w, h = SIZE.get(e["name"], (1, 1))
        if e.get("direction", 0) in (4, 12):
            w, h = h, w
        x, y = e["position"]["x"], e["position"]["y"]
        if e["name"] == "asteroid-collector":   # vordere Reihe ragt ins All, nur die hinteren 2 Reihen auf Fundament
            d = e.get("direction", 0)
            xi, yi = round(x - 1.5), round(y - 1.5)
            if d == 0: return range(xi, xi + 3), range(yi + 1, yi + 3)
            if d == 8: return range(xi, xi + 3), range(yi, yi + 2)
            if d == 4: return range(xi, xi + 2), range(yi, yi + 3)
            return range(xi + 1, xi + 3), range(yi, yi + 3)
        return range(round(x - w / 2), round(x + w / 2)), range(round(y - h / 2), round(y + h / 2))

    def fill_tiles(self, name, margin=0):
        """Fundament: jede Zeile von der linken bis zur rechten belegten Kachel füllen."""
        rows = {}
        for e in self.ents:
            xr, yr = self.footprint(e)
            for y in yr:
                lo, hi = rows.get(y, (10**9, -10**9))
                rows[y] = (min(lo, xr.start), max(hi, xr.stop - 1))
        empty = set()
        for e in self.ents:
            if e["name"] == "asteroid-collector":
                xr, yr = self.footprint(e)
                d = e.get("direction", 0)
                for x in xr:
                    for y in yr:
                        for k in range(1, 6):
                            if d == 0: empty.add((x, yr.start - k))
                            if d == 8: empty.add((x, yr.stop - 1 + k))
                            if d == 4: empty.add((xr.stop - 1 + k, y))
                            if d == 12: empty.add((xr.start - k, y))
            if e["name"] == "thruster":      # Abgasstrahl: dahinter muss bis 90 Felder alles frei sein
                xr, yr = self.footprint(e)
                for x in xr:
                    for y in range(yr.stop, yr.stop + 91):
                        empty.add((x, y))
        for y, (lo, hi) in rows.items():
            for x in range(lo - margin, hi + 1 + margin):
                if (x, y) not in empty:
                    self.tile(name, x, y)

    def wire(self, a, b):
        self.wires.append([a, 5, b, 5])

    def autowire(self):
        """Strommasten als minimaler Spannbaum verbinden (Kupferkabel)."""
        poles = [e for e in self.ents if e["name"] in POLE_REACH]
        par = {p["entity_number"]: p["entity_number"] for p in poles}

        def find(i):
            while par[i] != i:
                par[i] = par[par[i]]; i = par[i]
            return i
        pairs = []
        for i, a in enumerate(poles):
            for b in poles[i + 1:]:
                d = math.dist((a["position"]["x"], a["position"]["y"]), (b["position"]["x"], b["position"]["y"]))
                if d <= min(POLE_REACH[a["name"]], POLE_REACH[b["name"]]):
                    pairs.append((d, a["entity_number"], b["entity_number"]))
        for d, a, b in sorted(pairs):
            if find(a) != find(b):
                par[find(a)] = find(b)
                self.wire(a, b)
        roots = {find(p["entity_number"]) for p in poles}
        assert len(roots) <= 1, f"{self.label}: Strommasten nicht alle verbunden ({len(roots)} Netze)"

    def to_obj(self):
        bp = {"item": "blueprint", "label": self.label, "version": VERSION,
              "icons": [{"signal": ({"type": t, "name": n} if t else {"name": n}), "index": i + 1}
                        for i, (t, n) in enumerate((x if isinstance(x, tuple) else (None, x)) for x in self.icons)],
              "entities": self.ents}
        if self.desc:
            bp["description"] = self.desc
        if self.tiles:
            bp["tiles"] = [{"name": n, "position": {"x": x, "y": y}} for (x, y), n in sorted(self.tiles.items())]
        if self.wires:
            bp["wires"] = self.wires
        return {"blueprint": bp}


def book(label, items, desc="", icons=()):
    bps = []
    for i, it in enumerate(items):
        o = it.to_obj() if isinstance(it, BP) else it
        o = dict(o); o["index"] = i
        bps.append(o)
    b = {"item": "blueprint-book", "label": label, "version": VERSION, "active_index": 0, "blueprints": bps,
         "icons": [{"signal": {"name": n}, "index": i + 1} for i, n in enumerate(icons)]}
    if desc:
        b["description"] = desc
    return {"blueprint_book": b}


def encode(obj):
    return "0" + base64.b64encode(zlib.compress(json.dumps(obj, separators=(",", ":"), ensure_ascii=False).encode(), 9)).decode()


def decode(s):
    s = s.split()[0]  # nur der Blueprint-String, Text dahinter ignorieren
    return json.loads(zlib.decompress(base64.b64decode(s[1:])))


# ---------- Schienen ("Turtle"): Geometrie im Spiel 2.1 vermessen ----------
# Ausgangslage: Gleisende P, Fahrtrichtung Nord. Teile relativ zu P.
_RIGHT = [("curved-rail-a", 0, -2, 2), ("curved-rail-b", 2, -7, 2), ("curved-rail-b", 6, -11, 12), ("curved-rail-a", 11, -13, 12)]
_LEFT = [("curved-rail-a", 0, -2, 0), ("curved-rail-b", -2, -7, 0), ("curved-rail-b", -6, -11, 6), ("curved-rail-a", -11, -13, 6)]


def _rot(x, y, k):
    for _ in range(k % 4):
        x, y = -y, x
    return x, y


class Rail:
    """Zeichnet ein Gleis. Position = Gleisende (Mittellinie), heading 0..3 = N,E,S,W."""

    def __init__(self, bp, x, y, heading=0):
        self.bp, self.x, self.y, self.h = bp, x, y, heading

    def _put(self, name, dx, dy, d):
        rx, ry = _rot(dx, dy, self.h)
        dd = (d + 4 * self.h) % 16
        if name in ("straight-rail", "half-diagonal-rail"):
            dd %= 8
        key = (name, self.x + rx, self.y + ry, dd)
        seen = self.bp.__dict__.setdefault("_rails", set())
        if key not in seen:   # sich überlagernde Gleise (Weichen, Kreuzungen) nur einmal setzen
            seen.add(key)
            self.bp.add(name, self.x + rx, self.y + ry, dd)

    def _move(self, dx, dy):
        dx, dy = _rot(dx, dy, self.h)
        self.x += dx; self.y += dy

    # 45°-Stücke (im Spiel 2.1 vermessen): diag = "R" heißt 45° rechts von h, "L" 45° links
    def half(self, right=True):
        """Von gerade auf 45° diagonal abbiegen (erste Hälfte einer 90°-Kurve)."""
        assert not getattr(self, "diag", None)
        for name, dx, dy, d in (_RIGHT[:2] if right else _LEFT[:2]):
            self._put(name, dx, dy, d)
        self._move(4 if right else -4, -9)
        self.diag = "R" if right else "L"
        return self

    def diagonal(self, n):
        """n diagonale Gleisstücke (je 2 Felder seitlich und vor)."""
        sx = 1 if self.diag == "R" else -1
        for _ in range(n):
            self._put("straight-rail", sx, -1, 2 if sx > 0 else 6)
            self._move(2 * sx, -2)
        return self

    def unhalf(self):
        """Von 45° zurück auf die ursprüngliche Richtung (S-Kurve = half + diagonal + unhalf)."""
        if self.diag == "R":
            self._put("curved-rail-a", 4, -7, 10); self._put("curved-rail-b", 2, -2, 10); self._move(4, -9)
        else:
            self._put("curved-rail-a", -4, -7, 8); self._put("curved-rail-b", -2, -2, 8); self._move(-4, -9)
        self.diag = None
        return self

    def signal(self, chain=False, back=0):
        """Signal am aktuellen Gleisende für Züge in Fahrtrichtung (rechts vom Gleis). back = Felder zurück (gerade)."""
        x, y = self.pos_ahead(0.5 - back, 1.5)
        self.bp.add("rail-chain-signal" if chain else "rail-signal", x, y, (4 * self.h + 8) % 16)
        return self

    def straight(self, tiles):
        assert tiles % 2 == 0
        for _ in range(tiles // 2):
            self._put("straight-rail", 0, -1, 0)
            dx, dy = _rot(0, -2, self.h)
            self.x += dx; self.y += dy
        return self

    def pos_ahead(self, ahead, side=0):
        """Punkt 'ahead' Felder voraus, 'side' Felder nach rechts (für Signale/Haltestellen)."""
        dx, dy = _rot(side, -ahead, self.h)
        return self.x + dx, self.y + dy

    def turn(self, right=True):
        for name, dx, dy, d in (_RIGHT if right else _LEFT):
            self._put(name, dx, dy, d)
        dx, dy = _rot(13 if right else -13, -13, self.h)
        self.x += dx; self.y += dy
        self.h = (self.h + (1 if right else -1)) % 4
        return self
