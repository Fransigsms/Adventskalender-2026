# 🕯️ Tag 8 – Funktionen richtig nutzen

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–7

## Heute lernst du
- Standardwerte für Parameter
- Beliebig viele Argumente mit `*args`
- Nur-benannte Argumente (keyword-only)
- Mehrere Werte zurückgeben, Docstrings

## Die Lektion
```python
def begruesse(name, gruss="Hallo"):      # gruss hat einen Standardwert
    """Gibt eine Begrüßung zurück."""    # Docstring: Beschreibung der Funktion
    return f"{gruss} {name}!"

begruesse("Anna")                  # "Hallo Anna!"
begruesse("Anna", "Moin")          # "Moin Anna!"
begruesse(name="Anna", gruss="Hi") # benannte Argumente

def summe(*zahlen):                # *zahlen sammelt alle Argumente in einem Tuple
    total = 0
    for z in zahlen:
        total += z
    return total

summe(1, 2, 3)   # 6

def minmax(zahlen):
    return min(zahlen), max(zahlen)   # gibt ein Paar zurück

kleinster, groesster = minmax([3, 1, 7])   # "Entpacken"
```
- Eine Funktion ohne `return` gibt `None` zurück.
- Variablen *in* der Funktion sind lokal – außerhalb nicht sichtbar.
- Gute Funktionen tun **eine** Sache und haben einen sprechenden Namen.

## Deine Aufgabe (`aufgabe.py`)
1. `begruesse(name, gruss="Hallo")` → `"Hallo Anna!"`
2. `summe(*zahlen)` – Summe beliebig vieler Zahlen. `summe()` → `0`
3. `statistik(zahlen)` → Dict `{"min": ..., "max": ..., "summe": ..., "mittel": ...}`; `mittel` auf 2 Stellen gerundet. Bei leerer Liste: leeres Dict `{}`.
4. `weihnachtskarte(an, von="dem Weihnachtsmann", *, text="Frohe Weihnachten!")` →
   `"Liebe/r Anna, Frohe Weihnachten! Herzliche Grüße von dem Weihnachtsmann"`.
   (Das `*` vor `text` bedeutet: `text` muss *benannt* übergeben werden.)

## Prüfen
```bash
python kalender.py test 8
```

## Bonus
Schreibe `preis_mit_steuer(preis, steuer=0.19)` und rufe sie einmal mit und einmal ohne zweites Argument auf.
