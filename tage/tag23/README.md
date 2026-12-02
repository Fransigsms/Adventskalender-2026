# 🕯️ Tag 23 – Die Kommandozeile (argparse)

⏱️ ca. 30 Minuten · Vorwissen: Tag 11, 21, 22

## Heute lernst du
- Programme über Argumente steuern: `python -m wichtel person Anna`
- `argparse`: Parameter, Optionen, **Unterbefehle** (wie `git commit`)
- Exit-Codes: `0` = alles gut, `1` = Fehler
- Fehler auf `stderr` ausgeben

## Die Lektion
```python
import argparse, sys

parser = argparse.ArgumentParser(prog="tool")
parser.add_argument("--datei", default="daten.json")      # Option mit Standardwert
sub = parser.add_subparsers(dest="befehl", required=True)  # Unterbefehle

p = sub.add_parser("person")
p.add_argument("name")                                      # Pflicht-Argument
p.add_argument("--budget", type=float)                      # optional, wird zu float
p.add_argument("--kind", type=int, metavar="ALTER")

args = parser.parse_args(["--datei", "x.json", "person", "Anna", "--budget", "25"])
print(args.befehl, args.name, args.budget, args.kind, args.datei)
# person Anna 25.0 None x.json
```
Fehler gehören nach **stderr**, normale Ausgabe nach **stdout**:
```python
print("Fehler: ...", file=sys.stderr)
return 1
```
Ein Programm sollte nicht mit einem Python-Traceback enden, wenn der Nutzer sich vertippt – sondern mit einer verständlichen Meldung.

## Deine Aufgabe (`projekt/wichtel/cli.py`)
Schreibe `main(argv=None)`. Es gibt die globale Option `--datei` (Standard `wichtel.json`) und diese Unterbefehle:

| Befehl | Wirkung & Ausgabe |
|---|---|
| `person NAME [--budget X] [--kind ALTER]` | neue `Person` (bzw. `Kind`, falls `--kind` angegeben). Ohne `--budget` gilt der Standard der Klasse. Ausgabe: `Person Anna hinzugefügt.` |
| `geschenk NAME PREIS FUER` | Ausgabe: `Geschenk Buch (12.50 €) für Anna notiert.` |
| `auslosen [--seed N]` | lost aus (mit `--seed` wiederholbar). Ausgabe: `Auslosung fertig. Mit 'bescherung' wird sie verkündet!` |
| `bericht` | druckt den Bericht aus Tag 22 |

Ablauf in `main`:
1. Argumente parsen · 2. `Wichtelrunde.laden(args.datei)` · 3. Befehl ausführen · 4. bei Änderungen `runde.speichern(args.datei)`.
5. Tritt ein `ValueError` auf: `Fehler: <Meldung>` nach **stderr**, Rückgabe `1`. Sonst `0`.

💡 Tipp: Ein Dictionary `BEFEHLE = {"person": cmd_person, ...}` mit je einer kleinen Funktion pro Befehl hält `main` kurz. `main` **gibt den Exit-Code zurück** (statt `sys.exit`), das macht es testbar.

## Prüfen
```bash
python kalender.py test 23
```
Und dann ausprobieren (im Ordner `projekt/`):
```bash
python -c "from wichtel.cli import main; main(['person', 'Anna'])"
```
(Ab morgen geht das schöner mit `python -m wichtel`.)

## Bonus
Nutze `help="..."` bei jedem Argument und rufe `... main(['--help'])` auf – dein Tool dokumentiert sich selbst.
