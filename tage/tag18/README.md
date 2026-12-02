# 🕯️ Tag 18 – Wichtel-Auslosung

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–17

## Heute lernst du
- Einen **Algorithmus** entwerfen: Problem → Regeln → Lösung
- `random.shuffle`, `zip`, `all()`
- Mit einem **injizierten Zufallsgenerator** testbar machen (Tag 14)
- Eingaben prüfen und `ValueError` auslösen

## Das Problem
Jede Person beschenkt genau eine andere, jede wird genau einmal beschenkt, **niemand beschenkt sich selbst**. Optional gibt es *Ausnahmen*: Paare, die nicht vorkommen dürfen (z. B. Pärchen, die sich sowieso etwas schenken).

Ergebnis: ein Dict `{geber: empfaenger}`, z. B. `{"Anna": "Ben", "Ben": "Carla", "Carla": "Anna"}`.

## Eine einfache Strategie
1. Mische die Namen: Kopie der Liste, dann `rng.shuffle(kopie)`.
2. Verbinde Geber und gemischte Empfänger paarweise: `zip(namen, kopie)`.
3. Prüfe mit `all(...)`, ob kein Geber sich selbst zieht und kein Paar in `ausnahmen` steht.
4. Gültig? Fertig. Sonst: nochmal mischen (höchstens 1000 Versuche), danach `ValueError`.

Das heißt „Ausprobieren und prüfen“ (*rejection sampling*) – für eine Wichtelrunde völlig ausreichend und einfach zu verstehen.
```python
import random
rng = rng or random.Random()   # kein rng übergeben? Dann einen neuen erzeugen
```

## Deine Aufgabe (`projekt/wichtel/auslosung.py`)
Schreibe `auslosen(namen, ausnahmen=None, rng=None)`:
- Weniger als 2 Namen → `ValueError`
- Doppelte Namen → `ValueError`
- Die übergebene Liste **nicht** verändern (arbeite mit einer Kopie)
- Keine gültige Lösung gefunden → `ValueError`

## Prüfen
```bash
python kalender.py test 18
```

## Bonus
Warum ist das Verfahren bei zwei Personen und einer Ausnahme (`Anna → Ben`) unlösbar? Und wie viele Versuche braucht es im Schnitt bei 10 Personen? Probiere es aus!
