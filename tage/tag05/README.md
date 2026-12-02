# 🕯️ Tag 5 – Schleifen

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–4

## Heute lernst du
- `for`-Schleife mit `range()`
- `while`-Schleife
- Schleifen-Muster: Summe bilden, Liste aufbauen, Text zusammensetzen

## Die Lektion
```python
for i in range(3):          # 0, 1, 2
    print(i)

for i in range(1, 4):       # 1, 2, 3   (Ende wird NICHT mitgezählt)
    print(i)

for i in range(10, 0, -1):  # 10, 9, ... 1  (Schrittweite -1)
    print(i)

summe = 0
for zahl in range(1, 5):
    summe += zahl           # += heißt: summe = summe + zahl
print(summe)                # 10

kontostand = 100
while kontostand < 200:     # läuft, solange die Bedingung stimmt
    kontostand *= 2
```
Eine Liste (mehr dazu morgen) baust du so auf:
```python
ergebnis = []
for i in range(3):
    ergebnis.append(i * 10)   # [0, 10, 20]
```
⚠️ Bei `while` musst du dafür sorgen, dass die Bedingung irgendwann falsch wird – sonst läuft es ewig (Abbruch: `Strg+C`).

## Deine Aufgabe (`aufgabe.py`)
1. `countdown(start)` → Liste `[start, ..., 1]`. `countdown(3)` → `[3, 2, 1]`
2. `summe_bis(n)` → Summe aller Zahlen von 1 bis n (einschließlich)
3. `tage_bis_verdoppelt(start, ziel)` → wie oft musst du `start` verdoppeln, bis es `>= ziel` ist? (`while`)
4. `tannenbaum(hoehe)` → mehrzeiliger String (Zeilen mit `"\n"` verbunden, **kein** Zeilenumbruch am Ende):
```
tannenbaum(3) ergibt:
  *
 ***
*****
```
In Zeile `i` (ab 1): `hoehe - i` Leerzeichen, dann `2*i - 1` Sternchen.

Sieh dir deinen Baum an: `print(tannenbaum(6))` 🎄

## Prüfen
```bash
python kalender.py test 5
```

## Bonus
Füge einen Stamm hinzu (zwei Zeilen mit `|`).
