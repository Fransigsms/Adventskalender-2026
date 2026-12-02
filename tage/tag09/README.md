# 🕯️ Tag 9 – Tuples, Sets & zip

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–8

## Heute lernst du
- **Tuple**: feste, unveränderliche „Listen“ – ideal für Paare
- **Set**: Menge ohne Duplikate, mit Mengenoperationen
- `zip()` – zwei Listen paarweise verbinden

## Die Lektion
```python
paar = ("Anna", 12)       # Tuple (runde Klammern)
name, alter = paar        # Entpacken
# paar[0] = "Ben"         # ❌ Tuples sind unveränderlich

a = {"Buch", "Lego", "Tee"}   # Set (geschweifte Klammern, keine Schlüssel)
b = {"Lego", "Schal"}
print(a & b)    # Schnittmenge: {"Lego"}
print(a | b)    # Vereinigung
print(a - b)    # in a, aber nicht in b
print(a ^ b)    # in genau einem von beiden
print(len({1, 1, 2}))     # 2 – Duplikate verschwinden

namen = ["Anna", "Ben"]
alter = [12, 9]
print(list(zip(namen, alter)))   # [("Anna", 12), ("Ben", 9)]
```
Sets haben **keine feste Reihenfolge** – nutze `sorted(menge)`, wenn du eine brauchst.

## Deine Aufgabe (`aufgabe.py`)
1. `gemeinsame_wuensche(a, b)` – sortierte Liste der Wünsche, die in beiden Listen vorkommen.
2. `nur_bei_einem(a, b)` – sortierte Liste der Wünsche, die in genau einer Liste vorkommen.
3. `anzahl_verschiedener(liste)` – wie viele *verschiedene* Elemente?
4. `tausche(paar)` – `("a", "b")` → `("b", "a")`.
5. `paare_bilden(namen, geschenke)` – Liste von Tuples `(name, geschenk)` (zip).

## Prüfen
```bash
python kalender.py test 9
```

## Bonus
Mit `dict(zip(namen, geschenke))` bekommst du direkt ein Dictionary. Probier's aus!
