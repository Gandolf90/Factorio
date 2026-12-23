#!/usr/bin/env python3
"""Erzeugt die Blaupausen-Bücher Start/Mittel/Late und optional die Testdatei für bpcheck.

  python3 tools/gen.py            # schreibt Blueprints/Books/...
  python3 tools/gen.py --test DIR # schreibt zusätzlich DIR/tests.lua (Prüf-Mod)
"""
import json, os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from bp import BP, book, encode, decode
import books

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def lua(v):
    if v is None: return "nil"
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, (int, float)): return repr(v)
    if isinstance(v, str): return json.dumps(v, ensure_ascii=False)
    if isinstance(v, (list, tuple)): return "{" + ",".join(lua(x) for x in v) + "}"
    if isinstance(v, dict): return "{" + ",".join(f"[{lua(k)}]={lua(x)}" for k, x in v.items()) + "}"
    raise TypeError(v)


def slug(t):
    t = t.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"), ("°", "")):
        t = t.replace(a, b)
    return "-".join("".join(c if c.isalnum() else " " for c in t).split())


def test_entry(bp):
    """Ein Test pro Variante (bp.variants = [(Name, sim-Zusatz)]), sonst einer."""
    out = []
    for suffix, extra in (getattr(bp, "variants", None) or [("", {})]):
        t = _test_entry(getattr(bp, "test_bp", bp), extra)
        if suffix: t["name"] += " – " + suffix
        out.append(t)
    return out


def _test_entry(bp, extra):
    s = dict(bp.sim); s.update(extra)
    cnt = Counter(e["name"] for e in bp.ents)
    name = min((n for n in cnt if n not in ("space-platform-hub", "offshore-pump")), key=lambda n: (cnt[n], n))
    pts = [e["position"] for e in bp.ents if e["name"] == name]
    s["anchor"] = {"name": name, "x": min(p["x"] for p in pts), "y": min(p["y"] for p in pts)}
    s["counts"] = {n: c for n, c in cnt.items() if n != "space-platform-hub"}
    s["count"] = sum(1 for e in bp.ents if e["name"] != "space-platform-hub")
    if "in_x" not in s and s.get("sim") == "smelter":
        pass
    s["name"] = bp.label
    s["str"] = encode(bp.to_obj())
    if "ore" in s: s["ore"] = list(s["ore"])
    if "pre_tiles" in s: s["pre_tiles"] = [list(t) for t in s["pre_tiles"]]
    if "anchor_in" in s: del s["anchor_in"]
    return s


def main():
    out_dir = os.path.join(ROOT, "Blueprints", "Books")
    tests = []
    all_books = []
    readme = ["# Blaupausen-Bücher", "",
              "Automatisch erzeugt mit `tools/gen.py` und im echten Factorio (Headless, gleiche Version wie der Server) geprüft mit `tools/check.sh`.",
              "Import im Spiel: Inhalt von `buch.txt` kopieren -> Blaupausen-Bibliothek -> *Zeichenkette importieren*. Einzelne Blaupausen liegen daneben.", ""]
    import shutil
    keys = {b[0] for b in books.BOOKS}
    for old in os.listdir(out_dir):   # Ordner alter Bücher (z. B. nach Umbenennen) entfernen
        if os.path.isdir(os.path.join(out_dir, old)) and old not in keys:
            shutil.rmtree(os.path.join(out_dir, old))
    for key, title, desc, icons, items in books.BOOKS:
        d = os.path.join(out_dir, key)
        os.makedirs(d, exist_ok=True)
        objs = []
        readme += [f"## {title}", "", desc, "", f"Datei: [`{key}/buch.txt`]({key}/buch.txt)", ""]
        for f in os.listdir(d):
            if f != "buch.txt" and f.endswith(".txt"):
                os.remove(os.path.join(d, f))
        for i, it in enumerate(items, 1):
            if isinstance(it, BP):
                objs.append(it)
                tests.extend(test_entry(it))
                fn = f"{i:02d}-{slug(it.label)}.txt"
                open(os.path.join(d, fn), "w").write(encode(it.to_obj()) + "\n")
                readme.append(f"- **{it.label}** ([einzeln]({key}/{fn})) – {it.desc}")
            else:  # vorhandene Blaupause aus dem Repo (Pfad)
                o = decode(open(os.path.join(ROOT, it)).read())
                if "blueprint" in o and not o["blueprint"].get("label"):
                    o["blueprint"]["label"] = os.path.splitext(os.path.basename(it))[0].replace("_", " ")
                objs.append(o)
                lbl = o.get("blueprint", {}).get("label") or os.path.basename(it)
                readme.append(f"- **{lbl}** – übernommen aus [`{it}`](../../{it})")
        readme.append("")
        bk = book(title, objs, desc, icons)
        all_books.append(bk)
        s = encode(bk)
        assert decode(s)["blueprint_book"]["label"] == title
        open(os.path.join(d, "buch.txt"), "w").write(s + "\n")
        print(f"{key}: {len(objs)} Blaupausen, {len(s)} Zeichen")
    s = encode(book("Josuas Sammlung", all_books, "Alle Themen-Bücher in einem (Züge, Wissenschaft, Schaltkreise, Rohstoffe, Energie, Öl, ..., Planeten).", ["blueprint-book"]))
    open(os.path.join(out_dir, "alle-buecher.txt"), "w").write(s + "\n")
    readme.insert(3, "**Alles auf einmal:** [`alle-buecher.txt`](alle-buecher.txt) enthält alle Bücher in einem Buch.\n")
    open(os.path.join(out_dir, "README.md"), "w").write("\n".join(readme))
    if "--test" in sys.argv:
        p = sys.argv[sys.argv.index("--test") + 1]
        only = os.environ.get("ONLY")
        if only: tests = [t for t in tests if any(o.lower() in t["name"].lower() for o in only.split("|"))]   # ONLY="a|b"
        open(os.path.join(p, "tests.lua"), "w").write("return " + lua(tests) + "\n")
        print(f"{len(tests)} Tests geschrieben")


if __name__ == "__main__":
    main()
