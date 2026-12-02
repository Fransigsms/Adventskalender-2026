# 🕯️ Tag 10 – Comprehensions & Sortieren

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–9

## Heute lernst du
- List Comprehensions: Listen elegant in einer Zeile bauen
- Dict Comprehensions
- `sorted()` mit `key=` und `lambda`

## Die Lektion
```python
# Schleife ...
quadrate = []
for x in range(1, 4):
    quadrate.append(x * x)
# ... und dasselbe als Comprehension:
quadrate = [x * x for x in range(1, 4)]          # [1, 4, 9]

gerade = [x for x in range(10) if x % 2 == 0]    # mit Filter
gross = [w.upper() for w in ["a", "b"]]         # umwandeln

preise = {name: p for name, p in [("Buch", 12), ("Tee", 6)]}   # Dict Comprehension

paare = [("Buch", 12), ("Tee", 6), ("Lego", 40)]
sorted(paare, key=lambda paar: paar[1])                 # nach Preis aufsteigend
sorted(paare, key=lambda paar: paar[1], reverse=True)   # absteigend
```
`lambda paar: paar[1]` ist eine winzige namenlose Funktion – hier „gib mir das zweite Element“. Wenn die Comprehension unleserlich wird, nimm lieber eine normale Schleife!

## Deine Aufgabe (`aufgabe.py`)
1. `quadrate(n)` – `[1, 4, 9, ...]` für 1..n
2. `nur_gerade(zahlen)` – nur die geraden Zahlen, Reihenfolge behalten
3. `grossbuchstaben(woerter)` – alle Wörter in GROSS
4. `nach_preis_sortiert(paare)` – Liste von `(name, preis)`, **teuerste zuerst**
5. `preise_dict(paare)` – aus `[(name, preis), ...]` ein Dict (Dict Comprehension)
6. `lange_woerter(text, minlaenge)` – Wörter des Textes (an Leerzeichen getrennt) mit mindestens `minlaenge` Zeichen

## Prüfen
```bash
python kalender.py test 10
```

## Bonus
Sortiere Wörter nach Länge, bei Gleichstand alphabetisch: `key=lambda w: (len(w), w)`.
