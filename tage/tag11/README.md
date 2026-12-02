# 🕯️ Tag 11 – Fehler behandeln

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–10

## Heute lernst du
- Was eine **Exception** ist und wie du sie liest
- `try` / `except` / `else` / `finally`
- Eigene Fehler auslösen mit `raise`

## Die Lektion
```python
int("abc")       # ValueError: invalid literal for int() ...
10 / 0           # ZeroDivisionError
[1, 2][5]        # IndexError
{"a": 1}["b"]    # KeyError
```
So fängst du Fehler ab, statt dass das Programm abstürzt:
```python
try:
    zahl = int(eingabe)
except ValueError:
    zahl = 0             # Plan B
```
Fange immer **gezielt** den erwarteten Fehler (`except ValueError`), nie blind alles.

Eigene Fehler auslösen – damit Fehlbenutzung sofort auffällt:
```python
def pruefe_alter(alter):
    if alter < 0:
        raise ValueError("Das Alter darf nicht negativ sein.")
```
Lesen von Fehlermeldungen: **Von unten nach oben lesen** – die letzte Zeile sagt, *was* passiert ist, darüber steht, *wo*.

## Deine Aufgabe (`aufgabe.py`)
1. `sicher_int(text, standard=0)` – wandelt in `int` um; bei Fehler `standard`.
2. `sicher_teilen(a, b)` – `a / b`, bei Division durch 0 → `None`.
3. `preis_parsen(text)` – `"12,50 €"` → `12.5`; auch `"7"` → `7.0` und `"3,99"` → `3.99`.
   Ungültiger Text (z. B. `"gratis"`) → `ValueError("Ungültiger Preis: gratis")`.
4. `pruefe_alter(alter)` – negativ oder > 150 → `ValueError`, sonst gib `alter` zurück.
5. `hole(liste, index, standard=None)` – Element oder `standard`, wenn der Index nicht existiert.

## Prüfen
```bash
python kalender.py test 11
```

## Bonus
Baue eine Endlosschleife, die `input()` so lange wiederholt, bis eine gültige Zahl eingegeben wurde.
