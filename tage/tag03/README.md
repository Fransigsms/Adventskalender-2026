# 🕯️ Tag 3 – Texte (Strings)

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–2

## Heute lernst du
- Strings bearbeiten: `upper()`, `lower()`, `strip()`, `title()`, `replace()`
- Zeichen abrufen mit Index `[0]` und Ausschnitte `[1:4]` (Slicing)
- `in` – ist etwas enthalten? · `len()` – Länge · `split()`/`join()`

## Die Lektion
```python
text = "  frohe weihnachten  "
print(text.strip())            # "frohe weihnachten"   (Leerzeichen weg)
print(text.strip().title())    # "Frohe Weihnachten"
print("weihnacht" in text)     # True
print(len("Tannenbaum"))       # 10

wort = "Tannenbaum"
print(wort[0])      # "T"   (Zählung startet bei 0!)
print(wort[-1])     # "m"   (-1 = letztes Zeichen)
print(wort[0:6])    # "Tannen" (von 0 bis vor 6)

teile = "Anna Maria Müller".split()   # ["Anna", "Maria", "Müller"]
print("-".join(teile))                # "Anna-Maria-Müller"
```
Strings sind **unveränderlich**: `text.upper()` liefert einen *neuen* String, `text` selbst bleibt gleich.

## Deine Aufgabe (`aufgabe.py`)
1. `titel(name)` → `"=== Wunschzettel von Anna ==="`
2. `initialen(voller_name)` → `"Anna Maria Müller"` → `"AMM"` (großgeschrieben)
3. `ist_weihnachtlich(text)` → `True`, wenn „weihnacht“ im Text vorkommt (egal ob groß/klein)
4. `bereinige(text)` → Leerzeichen am Rand entfernen und jedes Wort groß beginnen: `"  frohe   weihnachten "` → `"Frohe Weihnachten"` (Tipp: `split()` ohne Argument trennt bei beliebig vielen Leerzeichen)

## Prüfen
```bash
python kalender.py test 3
```

## Bonus
Schreibe `ist_palindrom("Lagerregal")` (vorwärts = rückwärts, Groß/Klein egal). Tipp: `text[::-1]`.
