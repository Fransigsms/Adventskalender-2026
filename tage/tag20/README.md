# 🕯️ Tag 20 – Speichern & Laden (Persistenz)

⏱️ ca. 30 Minuten · Vorwissen: Tag 13, 16, 17

## Heute lernst du
- Wie ein Programm sich Daten **über das Beenden hinaus** merkt
- Objekte ⇄ JSON: vom Objekt zum Dict (`als_dict`) und zurück
- Ein **Dispatch-Dict** (Typ-Name → Klasse) statt langer `if/elif`-Ketten

## Die Lektion
Schon an Tag 13 hast du JSON-Dateien geschrieben. Objekte kennt JSON aber nicht – deshalb haben unsere Klassen `als_dict()` und `aus_dict()`. Die Datei sieht am Ende so aus:
```json
{
  "personen": [
    {"typ": "person", "name": "Anna", "budget": 25.0, "wuensche": ["Buch"]},
    {"typ": "kind", "name": "Carla", "budget": 10.0, "wuensche": [], "alter": 8}
  ],
  "geschenke": [{"name": "Buch", "preis": 12.5, "fuer": "Anna"}],
  "zuordnung": {"Anna": "Carla", "Carla": "Anna"}
}
```
Beim Laden entscheidet das Feld `"typ"`, welche Klasse wiederhergestellt wird. Dafür eignet sich ein Dictionary:
```python
TYPEN = {"person": Person, "kind": Kind}
klasse = TYPEN[eintrag["typ"]]
objekt = klasse.aus_dict(eintrag)       # Polymorphie: jede Klasse weiß, wie sie sich aufbaut
```
Neue Typen später? Nur eine Zeile im Dict ergänzen.

## Deine Aufgabe (`projekt/wichtel/speicher.py`)
1. `personen_zu_daten(personen)` – Liste von `Person`/`Kind` → Liste von Dicts.
2. `daten_zu_personen(daten)` – umgekehrt. Unbekannter oder fehlender `"typ"` → `ValueError`.
3. `speichere(pfad, personen, geschenke, zuordnung=None)` – schreibt die JSON-Datei wie oben (UTF-8, `indent=2`, `ensure_ascii=False`). `zuordnung=None` → `{}`.
4. `lade(pfad)` → Tupel `(personen, geschenke, zuordnung)`. Datei fehlt → `([], [], {})`. Kaputtes JSON → `ValueError`.

## Prüfen
```bash
python kalender.py test 20
```

## Bonus
Ergänze eine Versionsnummer `"version": 1` in der Datei – wozu könnte die später nützlich sein?
