# 🕯️ Tag 14 – Module & die Standardbibliothek

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–13

## Heute lernst du
- `import` – fertigen Code benutzen (Pythons „Batterien sind dabei“)
- `datetime`/`date` für Kalenderrechnung
- `random` und `collections.Counter`
- Eigene Module: jede `.py`-Datei ist ein Modul

## Die Lektion
```python
from datetime import date, timedelta
import random
from collections import Counter

heiligabend = date(2026, 12, 24)
heute = date(2026, 12, 1)
print((heiligabend - heute).days)       # 23  (Differenz ist ein timedelta)
print(heute + timedelta(days=7))        # 2026-12-08
print(heute.weekday())                  # 0 = Montag ... 6 = Sonntag

wuerfel = random.Random(42)             # eigener Zufallsgenerator mit "Seed"
print(wuerfel.randint(1, 6))            # gleicher Seed -> immer gleiche Zahlen
print(wuerfel.choice(["Buch", "Lego"]))

print(Counter(["a", "b", "a"]).most_common(1))   # [("a", 2)]
```
💡 Ein `random.Random(seed)` ist wichtig für **Tests**: Zufall wird wiederholbar. Wir nutzen das in den kommenden Tagen noch viel.

Ein eigenes Modul benutzt du so: Liegt `hilfe.py` neben deinem Skript, genügt `import hilfe` oder `from hilfe import funktion`. Schau dir mal die Dateien im Ordner `projekt/wichtel/` an – ein ganzer Ordner mit `__init__.py` heißt **Package**.

## Deine Aufgabe (`aufgabe.py`)
1. `tage_bis_weihnachten(heute)` – Tage bis zum **25. Dezember** (`heute` ist ein `date`). Am 25.12. selbst → `0`; danach → Tage bis zum 25.12. des **nächsten** Jahres.
2. `wochentag_name(datum)` – `"Montag"` … `"Sonntag"` (Tipp: eine Liste + `weekday()`).
3. `adventssonntage(jahr)` – Liste der vier Adventssonntage (als `date`, aufsteigend). Der 4. Advent ist der letzte Sonntag **vor dem 25.12.** (am 24.12. zählt mit), die anderen liegen je 7 Tage davor.
4. `zufaelliges_geschenk(geschenke, rng)` – ein zufälliges Element mit `rng.choice`.
5. `haeufigstes(liste)` – das häufigste Element (mit `Counter`), bei leerer Liste `None`.

## Prüfen
```bash
python kalender.py test 14
```

## Geschafft: Halbzeit! 🎉
Du kennst jetzt die Grundlagen. Ab morgen bauen wir ein echtes Programm: die **Wichtel-Werkstatt**.

## Bonus
Wie viele Tage sind es von *heute* bis zum nächsten 24.12.? Nutze `date.today()`.
