# 🕯️ Tag 7 – Dictionaries

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–6

## Heute lernst du
- Dictionaries (Schlüssel → Wert): Nachschlagen statt Durchnummerieren
- Lesen, Ändern, Löschen, `.get()`
- Über `.items()`, `.keys()`, `.values()` laufen

## Die Lektion
```python
geschenke = {"Buch": 12.5, "Lego": 40, "Schal": 15}

print(geschenke["Lego"])          # 40
geschenke["Tee"] = 6              # neu hinzufügen / überschreiben
print(geschenke.get("Auto", 0))   # 0  – kein Fehler, wenn der Schlüssel fehlt
del geschenke["Schal"]
print("Buch" in geschenke)        # True (prüft die Schlüssel)

for name, preis in geschenke.items():
    print(f"{name}: {preis} €")

print(sum(geschenke.values()))
```
Zählen mit einem Dict – ein extrem häufiges Muster:
```python
zaehler = {}
for wort in ["a", "b", "a"]:
    zaehler[wort] = zaehler.get(wort, 0) + 1   # {"a": 2, "b": 1}
```

## Deine Aufgabe (`aufgabe.py`)
`geschenke` ist immer ein Dict `{"Name": Preis}`.
1. `gesamtpreis(geschenke)` – Summe aller Preise.
2. `teuerstes(geschenke)` – Name des teuersten Geschenks (Tipp: `max(geschenke, key=geschenke.get)`). Bei leerem Dict: `None`.
3. `mit_rabatt(geschenke, prozent)` – **neues** Dict, alle Preise um `prozent` % reduziert und auf 2 Stellen gerundet. Das Original bleibt unverändert.
4. `haeufigkeit(woerter)` – Liste → Dict mit Anzahl: `["a","b","a"]` → `{"a": 2, "b": 1}`.
5. `guenstiger_als(geschenke, grenze)` – Liste der Namen mit Preis **unter** `grenze`, alphabetisch sortiert.

## Prüfen
```bash
python kalender.py test 7
```

## Bonus
Schreibe `umkehren(d)`, das aus `{"a": 1}` das Dict `{1: "a"}` macht.
