# 🎄 Tag 24 – Finale: Die Bescherung! 🎁

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–23

## Das letzte Türchen
Heute machst du aus deinen Bausteinen ein fertiges Programm – und feierst Heiligabend!

## Heute lernst du
- Ein Package als Programm startbar machen: `__main__.py` → `python -m wichtel`
- Alles zusammen in der Praxis ausprobieren
- Wohin du von hier aus weitergehen kannst

## Deine Aufgabe
**1. `wunsch`-Befehl** (`projekt/wichtel/cli.py`):
`wunsch PERSON TEXT` → `Wunsch 'Buch' für Ben notiert.`
Steht der Wunsch schon auf der Liste: `'Buch' steht schon auf der Liste von Ben.` (kein Fehler, Exit-Code 0). Unbekannte Person → Fehler wie gewohnt.

**2. `bescherung`-Befehl** – verkündet die Auslosung feierlich:
```
🎄 Die Bescherung beginnt!
🎁 Anna beschenkt Ben – Wünsche: Buch, Lego
🎁 Ben beschenkt Anna
Frohe Weihnachten! 🎅
```
- Eine Zeile pro Geber, **alphabetisch** nach Geber.
- Hat der Beschenkte Wünsche, kommt ` – Wünsche: ` + die Wünsche mit `", "` verbunden dazu.
- Wurde noch nicht ausgelost → `Fehler: Es wurde noch nicht ausgelost.` (Exit-Code 1).
- Diese Befehle ändern nichts an der Datei – speichere nur, wenn nötig.

**3. `projekt/wichtel/__main__.py`:** Rufe `main()` auf und gib den Rückgabewert an `sys.exit(...)` weiter. Vergiss nicht `if __name__ == "__main__":`.

## Prüfen
```bash
python kalender.py test 24
python kalender.py status        # dein Gesamtfortschritt: 24 von 24? 🏆
```

## Jetzt spielen! 🎅
Im Ordner `projekt/`:
```bash
python -m wichtel person Anna --budget 30
python -m wichtel person Ben
python -m wichtel person Carla --kind 8
python -m wichtel wunsch Carla "Malkasten"
python -m wichtel geschenk Malkasten 18 Carla
python -m wichtel bericht          # Carla ist über dem Kinder-Limit ⚠
python -m wichtel auslosen
python -m wichtel bescherung
```

## 🏁 Geschafft – und was jetzt?
Du hast in 24 Tagen von „Hallo Welt“ zu einem eigenen, getesteten Programm mit Klassen, Vererbung, Dateien, JSON und Kommandozeile gefunden. Wirklich stark! Ideen für den Januar:
- **Ausnahmen per CLI:** `--nicht ANNA BEN` für die Auslosung ergänzen
- **Wünsche löschen**, Geschenke auflisten, Personen entfernen
- **Eine kleine Weboberfläche** mit Flask oder FastAPI
- **Type Hints** (`def f(x: int) -> str`) und `mypy`
- **Pakete installierbar machen** (`pyproject.toml`)
- Weitere Lernquellen: [docs.python.org/de/3/tutorial](https://docs.python.org/de/3/tutorial/), *Automate the Boring Stuff*, Advent of Code (jedes Jahr im Dezember!)

Frohe Weihnachten! 🎅🎄
