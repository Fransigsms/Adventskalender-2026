# 🕯️ Tag 13 – JSON: Daten speichern

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–12

## Heute lernst du
- Was JSON ist: das Standardformat, um Daten (Dicts, Listen) in Dateien zu speichern
- `json.dumps` / `json.loads` (Text) und `json.dump` / `json.load` (Datei)
- Den Standardmodul-Import `import json`

## Die Lektion
```python
import json

daten = {"name": "Anna", "wuensche": ["Buch", "Lego"], "budget": 25.5}

text = json.dumps(daten, indent=2, ensure_ascii=False)   # Python -> JSON-Text
print(text)
zurueck = json.loads(text)                               # JSON-Text -> Python

with open("anna.json", "w", encoding="utf-8") as f:
    json.dump(daten, f, indent=2, ensure_ascii=False)    # direkt in Datei

with open("anna.json", encoding="utf-8") as f:
    geladen = json.load(f)
```
- `indent=2` macht die Datei lesbar. `ensure_ascii=False` lässt Umlaute lesbar (sonst `ü`).
- JSON kennt nur: Dict, Liste, Text, Zahl, `true/false`, `null`. Tuples werden zu Listen, eigene Objekte gehen nicht direkt (Tag 16!).
- Dict-Schlüssel werden immer zu Text.

## Deine Aufgabe (`aufgabe.py`)
1. `zu_json_text(daten)` – Python → hübscher JSON-Text (`indent=2`, Umlaute erhalten).
2. `aus_json_text(text)` – JSON-Text → Python.
3. `speichere_json(pfad, daten)` – schreibt `daten` als JSON-Datei (UTF-8, lesbar).
4. `lade_json(pfad, standard=None)` – liest eine JSON-Datei. Fehlt sie → `standard`. **Ist sie kaputt (kein gültiges JSON)** → `ValueError` mit der Nachricht `"Kaputte JSON-Datei: <pfad>"` (`json.JSONDecodeError` ist ein `ValueError`; fange ihn und löse deinen eigenen aus).
5. `gesamtwert_aus_datei(pfad)` – Datei enthält `{"Buch": 12.5, ...}` → Summe der Werte (fehlt die Datei → 0).

## Prüfen
```bash
python kalender.py test 13
```

## Bonus
Schau dir an, was passiert, wenn du ein Tuple oder ein `set` in `json.dumps` steckst.
