# 🕯️ Tag 12 – Dateien lesen & schreiben

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–11

## Heute lernst du
- Dateien öffnen mit `with open(...)`
- Lesen (`"r"`), Schreiben (`"w"`), Anhängen (`"a"`)
- `pathlib.Path` – moderner Umgang mit Dateipfaden

## Die Lektion
```python
from pathlib import Path

pfad = Path("wunsch.txt")

with open(pfad, "w", encoding="utf-8") as datei:   # "w" überschreibt!
    datei.write("Buch\n")                          # \n = Zeilenumbruch
    datei.write("Lego\n")

with open(pfad, "a", encoding="utf-8") as datei:   # "a" hängt an
    datei.write("Tee\n")

with open(pfad, "r", encoding="utf-8") as datei:
    inhalt = datei.read()          # alles als ein String
    # oder zeilenweise: for zeile in datei: ...

print(pfad.exists())               # gibt es die Datei?
print(pfad.read_text(encoding="utf-8").splitlines())  # Kurzform
```
- `with` schließt die Datei **automatisch** – immer verwenden.
- Gib immer `encoding="utf-8"` an, sonst gibt es Ärger mit Umlauten (Ä, ö, ß).
- `"w"` löscht den alten Inhalt – Vorsicht!

## Deine Aufgabe (`aufgabe.py`)
Alle Funktionen bekommen den `pfad` (ein `Path` oder String) als ersten Parameter.
1. `speichere_liste(pfad, zeilen)` – schreibt jede Zeile in eine eigene Textzeile.
2. `lade_liste(pfad)` – liest die Zeilen als Liste (ohne `\n`). **Existiert die Datei nicht → `[]`.** Leere Zeilen am Ende ignorieren.
3. `haenge_an(pfad, zeile)` – hängt eine Zeile an die Datei an (Datei wird bei Bedarf neu angelegt).
4. `zeilen_zaehlen(pfad)` – Anzahl der Zeilen (fehlt die Datei → 0).

## Prüfen
```bash
python kalender.py test 12
```
(Die Tests legen ihre Dateien in einem temporären Ordner an – bei dir bleibt kein Müll zurück.)

## Bonus
Zähle die Wörter in einer beliebigen Textdatei und gib die 3 häufigsten aus (Tag 7: `haeufigkeit`).
