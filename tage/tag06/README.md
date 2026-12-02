# 🕯️ Tag 6 – Listen

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–5

## Heute lernst du
- Listen erstellen, lesen und verändern
- `append`, `remove`, `insert`, `pop`, `sort`, `len`
- Index und Slicing (wie bei Strings!)
- Über Listen mit `for` laufen

## Die Lektion
```python
wunsch = ["Buch", "Lego", "Schal"]
print(wunsch[0])        # "Buch"
print(wunsch[-1])       # "Schal"
wunsch.append("Tee")    # hinten anfügen
wunsch.remove("Lego")   # ersten "Lego" entfernen
print(len(wunsch))      # 3
print("Tee" in wunsch)  # True
print(wunsch[1:3])      # Ausschnitt
print(wunsch[::2])      # jedes zweite Element
print(wunsch[::-1])     # umgedreht

for w in wunsch:
    print("Ich wünsche mir:", w)
```
💡 Listen sind **veränderbar**: `liste.append(x)` ändert die Liste selbst und gibt `None` zurück. `sorted(liste)` dagegen liefert eine *neue* sortierte Liste.

## Deine Aufgabe (`aufgabe.py`)
1. `hinzufuegen(liste, wunsch)` – hängt `wunsch` an, **falls noch nicht drin**. Gibt `True` zurück wenn neu, sonst `False`.
2. `entfernen(liste, wunsch)` – entfernt den Wunsch. `True` wenn er da war, sonst `False` (kein Absturz!).
3. `kuerzester_und_laengster(liste)` – gib `(kuerzester, laengster)` Wunsch nach Textlänge zurück. Tipp: `min(liste, key=len)`
4. `jeden_zweiten(liste)` – 1., 3., 5. … Element (Slicing!).
5. `umgekehrt(liste)` – neue Liste in umgekehrter Reihenfolge, Original bleibt unverändert.

## Prüfen
```bash
python kalender.py test 6
```

## Bonus
Gib deine Wunschliste nummeriert aus: `1. Buch`, `2. Lego` … (Tipp: `enumerate(liste, start=1)`).
