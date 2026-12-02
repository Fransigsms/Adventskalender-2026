# 🕯️ Tag 4 – Entscheidungen (if / elif / else)

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–3

## Heute lernst du
- Vergleiche: `==  !=  <  >  <=  >=`
- `if`, `elif`, `else`
- Wahrheitswerte `True`/`False` und `and`, `or`, `not`
- Einrückung (4 Leerzeichen) – in Python ist sie Pflicht!

## Die Lektion
```python
alter = 12
if alter < 13:
    print("Kind")
elif alter < 18:
    print("Jugendlich")
else:
    print("Erwachsen")
```
Python prüft von oben nach unten und führt **den ersten** passenden Block aus.

```python
brav = True
wetter_gut = False
if brav and not wetter_gut:    # beide Bedingungen müssen stimmen
    print("Geschenk! Aber draußen ist es ungemütlich.")
```
Mit `x % 3 == 0` prüfst du, ob `x` durch 3 teilbar ist (Rest 0).

## Deine Aufgabe (`aufgabe.py`)
1. `kategorie(alter)` → `"Kind"` (< 13), `"Jugendlich"` (< 18), sonst `"Erwachsen"`.
2. `bescherung_text(brav)` → `"Geschenke!"` wenn `brav`, sonst `"Kohle!"`.
3. `kerzen_status(n)` → 0: `"Keine Kerze brennt"`, 1: `"Eine Kerze brennt"`, 2–4: `"<n> Kerzen brennen"`, sonst `"Zu viele Kerzen!"`.
4. `jingle_bells(n)` – die berühmte Fizz-Buzz-Aufgabe, weihnachtlich:
   - durch 3 und 5 teilbar → `"Jingle Bells"`
   - nur durch 3 → `"Jingle"`
   - nur durch 5 → `"Bells"`
   - sonst die Zahl als Text, z. B. `"7"`

## Prüfen
```bash
python kalender.py test 4
```

## Bonus
Gib mit einer Schleife-Vorschau `jingle_bells(1)` bis `jingle_bells(15)` aus – morgen lernst du Schleifen!
