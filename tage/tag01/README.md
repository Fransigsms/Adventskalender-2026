# 🕯️ Tag 1 – Hallo, Python!

⏱️ ca. 30 Minuten · Vorwissen: keins

## Heute lernst du
- Wie du ein Python-Programm startest
- `print()` – Text ausgeben
- Variablen – Werte einen Namen geben
- f-Strings – Text und Werte mischen

## Erst einmal: Setup (10 Min.)
1. Installiere Python 3.10+ von <https://www.python.org/downloads/> (Windows: Haken bei *"Add Python to PATH"* setzen!).
2. Prüfe im Terminal: `python --version` (oder `python3 --version`).
3. Im Repo-Ordner: `pip install -r requirements.txt` (installiert `pytest`, unseren Test-Helfer).
4. Ein Editor deiner Wahl, z. B. VS Code. Alternativ: GitHub Codespaces (grüner *Code*-Button → *Codespaces*), dann ist alles schon da.

## Die Lektion
```python
print("Hallo Welt!")          # gibt Text aus

name = "Anna"                 # Variable: Name = Wert
kerzen = 1
print(f"{name} zündet {kerzen} Kerze an.")   # f-String: {…} wird ersetzt
```
- Text steht in Anführungszeichen (`"…"`), Zahlen nicht.
- Alles nach `#` ist ein Kommentar – Python ignoriert es.
- Variablennamen: klein, mit `_` statt Leerzeichen (`anzahl_kerzen`).

Probier es aus: `python` tippen, dann Zeilen eingeben (beenden mit `exit()`).

## Deine Aufgabe
Öffne `aufgabe.py` und ersetze die `TODO`-Stellen:
1. `begruessung(name)` soll `"Hallo Anna! Frohe Adventszeit!"` zurückgeben (für `name="Anna"`).
2. `kerzen_text(anzahl)` soll z. B. `"Es brennen 3 Kerzen."` zurückgeben.
3. Starte unten im Skript einmal selbst `print(...)` mit deinem Namen.

`return` heißt: „Gib diesen Wert an den Aufrufer zurück“ – dazu mehr an Tag 8.

## Prüfen
```bash
python kalender.py test 1
```
Grün = geschafft ✅. Rot? Die Fehlermeldung sagt dir, was fehlt.

## Bonus
Frag mit `input("Wie heißt du? ")` nach dem Namen und begrüße die Person.
