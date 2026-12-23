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

Fertige Bücher unter [`Blueprints/Books/`](Blueprints/Books/README.md) – **165 Blaupausen in 15 Büchern**, alle im echten Factorio (Headless, gleiche Version wie der Server) gebaut und 150 s lang laufen gelassen:

| Buch | Inhalt |
|---|---|
| Züge | Doppelgleis, Kurve, Kreuzungen, Wartebereich, End- und Durchgangsbahnhöfe, Flüssigkeitsbahnhöfe |
| Wissenschaft | rot bis gelb, Planeten-Wissenschaften, Promethium-Wissenschaft (Biter-Eier + Orbit-Plattform) |
| Schaltkreise | grün, rot, blau bis Quantenprozessoren |
| Schmelzen und Bergbau | Stein-/Stahl-/Elektroöfen, Bergbaufelder |
| Energie | Dampf, Solar, Atomkraft mit Uran-Kette, Kernbrennstoff, Fusion |
| Öl und Chemie | Pumpjacks, Raffinerie, Kohleverflüssigung, Kunststoff, Schwefel, Säure, Batterien, Brennstoffe |
| Zwischenprodukte | Motoren, Leichtbauteile, Roboterrahmen, Ziegel, Beton, Landfüllung |
| Logistik | Balancer, Main-Bus, Roboport-Raster |
| Militär | Verteidigung, Artillerie, alle Munition (Sprengstoff bis Railgun), Kapseln, Granaten |
| Module | Module 1–3, Qualität, Raketensilo |
| Raumschiffe | Orbit-Wissenschaft, Start-, Transport-, Munitions- und Promethium-Schiff, Schiffe aus dem Repo |
| Vulcanus, Fulgora, Gleba, Aquilo | je ein Buch mit den Linien des Planeten (Aquilo alles beheizt) |

Innerhalb eines Buchs von früh nach spät sortiert. [`alle-buecher.txt`](Blueprints/Books/alle-buecher.txt) enthält alles in einem Buch.
Erzeugt mit `tools/gen.py`, geprüft mit `tools/check.sh`. Server-Version und Mods stehen in [`SERVER.md`](SERVER.md).
Aktualisieren: Skill `factorio-repo-update` (`.claude/skills/`) bzw. `tools/server_stand.sh` → `tools/gen.py` → `tools/check.sh`.

**Gut zu wissen (Factorio 2.1, gemessen):** Raumplattformen sind ein einziges Stromnetz (keine Masten nötig). Asteroiden- und Promethium-Brocken stapeln nur bis 1 – der Hub (59 Plätze) läuft schnell voll, deshalb begrenzen die Schiffe hier per Schaltung, was die Sammler holen. Auf Aquilo friert ohne Wärme alles ein.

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
