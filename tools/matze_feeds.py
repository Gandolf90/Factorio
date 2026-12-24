"""Einspeisepunkte fremder Schmelzen finden: Bänder, von denen Greifarme nehmen, bis zum Bandanfang zurückverfolgen."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bp import decode

V = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
REACH = {"long-handed-inserter": 2}


def heads(path):
    ents = decode(open(path).read().strip())["blueprint"]["entities"]
    key = lambda x, y: (round(x * 2), round(y * 2))
    belts = {key(e["position"]["x"], e["position"]["y"]): e for e in ents if e["name"].endswith("transport-belt") or e["name"].endswith("underground-belt")}
    nxt = {}
    for k, e in belts.items():
        dx, dy = V[e.get("direction", 0)]
        x, y = k[0] / 2, k[1] / 2
        if e["name"].endswith("underground-belt") and e.get("type") == "input":
            for s in range(1, 11):   # passenden Ausgang suchen
                o = belts.get(key(x + dx * s, y + dy * s))
                if o and o["name"] == e["name"] and o.get("type") == "output" and o.get("direction", 0) == e.get("direction", 0):
                    nxt[k] = key(x + dx * s, y + dy * s)
                    break
        else:
            n = key(x + dx, y + dy)
            if n in belts:
                nxt[k] = n
    prev = {}
    for a, b in nxt.items():
        prev.setdefault(b, []).append(a)
    picks = set()
    for e in ents:
        if e["name"].endswith("inserter"):
            dx, dy = V[e.get("direction", 0)]
            r = REACH.get(e["name"], 1)
            picks.add(key(e["position"]["x"] + dx * r, e["position"]["y"] + dy * r))
    out = set()
    for p in picks & belts.keys():
        todo, seen = [p], set()
        while todo:
            k = todo.pop()
            if k in seen:
                continue
            seen.add(k)
            if prev.get(k):
                todo += prev[k]
            else:
                out.add(k)
    return sorted((x / 2, y / 2) for x, y in out)


if __name__ == "__main__":
    for f in sys.argv[1:]:
        print(os.path.basename(f), heads(f))
