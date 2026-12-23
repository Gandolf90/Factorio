# Factorio Blueprints Collection 🚀

Dieses Repository enthält eine strukturierte Sammlung von **Factorio Blueprints** – sortiert nach **Planeten**, **Spielphase** und **Spezialanwendungen**.  
Ziel ist es, Blueprints übersichtlich, wiederverwendbar und langfristig pflegbar abzulegen.

---

## 📁 Repository-Struktur

```
Blueprints/
├── Planets/
│   ├── Nauvis/
│   │   ├── EarlyGame/
│   │   ├── LateGame/
│   │   └── StarterBases/
│   ├── Gleba/
│   │   ├── EarlyGame/
│   │   ├── LateGame/
│   │   └── StarterBases/
│   ├── Vulcanus/
│   │   ├── EarlyGame/
│   │   ├── LateGame/
│   │   └── StarterBases/
│   ├── Fulgora/
│   │   ├── EarlyGame/
│   │   ├── LateGame/
│   │   └── StarterBases/
│   └── Aquilo/
│       ├── EarlyGame/
│       ├── LateGame/
│       └── StarterBases/
│
├── Trains/
│   ├── Stations/
│   ├── Intersections/
│   └── CompleteSystems/
│
├── Spaceships/
│   ├── EarlyGame/
│   ├── LateGame/
│   └── Specialized/
│
└── Endgame/
    ├── Megabases/
    ├── Science/
    └── Optimization/
```

---

## 📚 Blaupausen-Bücher (nach Thema)

Fertige Bücher unter [`Blueprints/Books/`](Blueprints/Books/README.md), ein Buch pro Thema: Züge, Wissenschaft, Schaltkreise, Schmelzen/Bergbau, Energie, Öl, Zwischenprodukte, Logistik, Militär, Module, Raumschiffe und je ein Buch für Vulcanus, Fulgora, Gleba, Aquilo. Innerhalb eines Buchs von früh nach spät sortiert.
Sie werden mit `tools/gen.py` erzeugt und mit `tools/check.sh` im echten Factorio geprüft. Server-Version und Mods stehen in [`SERVER.md`](SERVER.md).
Aktualisieren: Skill `factorio-repo-update` (`.claude/skills/`) bzw. `tools/server_stand.sh` → `tools/gen.py` → `tools/check.sh`.

---

## 🌍 Planeten-Blueprints

Jeder Planet besitzt einen eigenen Ordner mit folgender Unterteilung:

- **EarlyGame**  
  Blueprints für den frühen Spielverlauf mit begrenzten Ressourcen

- **LateGame**  
  Skalierbare und optimierte Blueprints für den späteren Spielverlauf

- **StarterBases**  
  Spezifische Startbasen, die besonders gut für den jeweiligen Planeten geeignet sind

---

## 🚆 Trains

Enthält alle Blueprint-Konzepte rund um Züge:

- Bahnhöfe
- Kreuzungen
- Komplette Zug- und Signalsysteme

---

## 🚀 Spaceships

Blueprints für Raumschiffe, aufgeteilt nach:

- Early Game
- Late Game
- Spezialschiffe (z. B. Transport, Kampf, automatisierte Routen)

---

## 🧠 Endgame

Blueprints für das **Endgame**:

- Megabases
- Hochoptimierte Wissenschaftsproduktion
- Performance- und UPS-Optimierungen

---

## 📝 Wichtiger Hinweis zu Commit-Messages

⚠️ **Achtung:**  
**Jede Commit-Message wird automatisch als Textnachricht an einen Telegram-Channel gesendet.**

👉 **Bitte wähle aussagekräftige, klare und verständliche Commit-Messages**, z. B.:

- `Add early game iron smelting blueprint for Nauvis`
- `Update Vulcanus starter base with improved power setup`
- `Add optimized 4-way train intersection for late game`
- `Fix belt balancing issue in endgame science blueprint`

❌ Vermeide bitte generische Nachrichten wie:
- `update`
- `fix`
- `changes`

Gute Commit-Messages helfen allen, Änderungen sofort zu verstehen – sowohl im Repository als auch im Telegram-Channel.

---

## 🤝 Beiträge & Erweiterungen

Neue Blueprints, Verbesserungen oder Optimierungen sind jederzeit willkommen.  
Bitte achte dabei auf:

- Saubere Ordnerstruktur
- Verständliche Dateinamen
- Aussagekräftige Commit-Messages

Viel Spaß beim Automatisieren! ⚙️
