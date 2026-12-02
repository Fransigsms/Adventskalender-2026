# 🕯️ Tag 22 – Der Bericht

⏱️ ca. 30 Minuten · Vorwissen: Tag 3, 10, 19, 21

## Heute lernst du
- Ausgaben formatieren: `f"{zahl:.2f}"` (2 Nachkommastellen)
- Bestehenden Code **wiederverwenden** (`budget.py` hast du schon geschrieben!)
- Ein exaktes Ausgabeformat umsetzen

## Die Lektion
Formatierung in f-Strings:
```python
preis = 7
print(f"{preis:.2f} €")      # "7.00 €"
print(f"{3.14159:.1f}")      # "3.1"
print(f"{'Anna':<10}|")      # "Anna      |"  (linksbündig, Breite 10)
```
Gute Programme erledigen Berechnung und Ausgabe an **getrennten Stellen**: `budget.py` rechnet, `bericht.py` formatiert. So kannst du später die Ausgabe ändern (z. B. als Tabelle oder HTML), ohne die Rechnung anzufassen.

## Deine Aufgabe (`projekt/wichtel/bericht.py`)
Schreibe `bericht(runde)`, das einen mehrzeiligen Text (Zeilen mit `"\n"` verbunden, **kein** `\n` am Ende) zurückgibt:
```
=== Wichtel-Bericht ===
Anna: 35.00 € von 20.00 € ⚠
Ben: 40.00 € von 50.00 €
Carla: 10.00 € von 15.00 €
Dieter: 0.00 € von 20.00 €
Gesamt: 85.00 €
```
Regeln:
- Erste Zeile: `=== Wichtel-Bericht ===`
- Eine Zeile pro Person, **alphabetisch** nach Name: `<Name>: <Kosten> € von <Limit> €`
  (Limit = `person.budget_limit()`, beide Zahlen mit 2 Nachkommastellen; Personen ohne Geschenke haben Kosten `0.00`)
- Liegt die Person über dem Limit, hänge ` ⚠` an die Zeile an (nutze `ueber_budget`)
- Letzte Zeile: `Gesamt: <Summe aller Geschenke> €`
- Eine leere Runde ergibt nur Kopf- und Gesamtzeile.

## Prüfen
```bash
python kalender.py test 22
```

## Bonus
Zeige auch die Auslosung im Bericht an, sofern `runde.zuordnung` nicht leer ist.
