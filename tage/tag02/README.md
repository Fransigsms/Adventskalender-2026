# 🕯️ Tag 2 – Rechnen mit Zahlen

⏱️ ca. 30 Minuten · Vorwissen: Tag 1

## Heute lernst du
- `int` (ganze Zahlen) und `float` (Kommazahlen)
- Rechenoperatoren: `+ - * / // % **`
- Funktionen mit Parametern (Vorgeschmack)
- `round()` und `divmod()`

## Die Lektion
```python
budget = 50
preis = 19.99
rest = budget - preis          # 30.01...
print(7 / 2)    # 3.5   normale Division (immer float)
print(7 // 2)   # 3     ganzzahlige Division
print(7 % 2)    # 1     Rest (Modulo)
print(2 ** 3)   # 8     Potenz
print(round(3.14159, 2))   # 3.14
print(divmod(17, 5))       # (3, 2)  -> 17 = 3*5 + 2
```
⚠️ Kommazahlen sind in Python (wie überall) nicht perfekt genau: `0.1 + 0.2` ist `0.30000000000000004`. Darum runden wir bei Geld mit `round(x, 2)`.

Eine **Funktion** bekommt Werte (Parameter) und gibt mit `return` ein Ergebnis zurück:
```python
def verdopple(x):
    return x * 2
```

## Deine Aufgabe (`aufgabe.py`)
1. `rest_budget(budget, preis1, preis2)` – was bleibt übrig? (Auf 2 Stellen runden)
2. `mit_rabatt(preis, prozent)` – Preis nach Rabatt, 2 Stellen. `mit_rabatt(80, 25)` → `60.0`
3. `plaetzchen_verteilen(anzahl, personen)` – gib ein Paar `(pro_person, uebrig)` zurück (Tipp: `divmod`).
4. `celsius_zu_fahrenheit(c)` – Formel `c * 9 / 5 + 32`.

## Prüfen
```bash
python kalender.py test 2
```

## Bonus
Wie viele Sekunden hat ein Tag? Berechne es in Python und gib es aus.
