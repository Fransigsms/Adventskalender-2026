# 🕯️ Tag 21 – Die Wichtelrunde: alles verbinden

⏱️ ca. 30 Minuten · Vorwissen: Tag 15–20

## Heute lernst du
- **Komposition**: Eine Klasse *besitzt* andere Objekte (statt von ihnen zu erben)
- Das Prinzip „eine zentrale Klasse koordiniert, spezialisierte Module erledigen die Arbeit“
- Module gegenseitig benutzen: `from wichtel import auslosung, speicher`

## Die Lektion
Du hast jetzt Bausteine: `Person`, `Kind`, `Geschenk`, `auslosen`, `speichere`/`lade`. Die Klasse `Wichtelrunde` hält alles zusammen:
```
Wichtelrunde
 ├── personen   {"Anna": Person, "Carla": Kind, ...}
 ├── geschenke  [Geschenk, ...]
 └── zuordnung  {"Anna": "Carla", ...}   (nach dem Auslosen)
```
Sie macht selbst wenig – sie **delegiert** an `auslosung.auslosen(...)` und `speicher.speichere(...)`. So bleibt jede Datei übersichtlich.

Namensfalle: Die Methode heißt `auslosen` und die Funktion im Modul auch. Darum importieren wir das **Modul** (`from wichtel import auslosung`) und rufen `auslosung.auslosen(...)` auf.

## Deine Aufgabe (`projekt/wichtel/runde.py`)
Implementiere `Wichtelrunde`:
1. `__init__` – `personen = {}`, `geschenke = []`, `zuordnung = {}`.
2. `person(name)` – die Person mit diesem Namen; sonst `ValueError("Unbekannte Person: <name>")`.
3. `person_hinzufuegen(person)` – Namen müssen eindeutig sein, sonst `ValueError`.
4. `geschenk_hinzufuegen(name, preis, fuer)` – prüft, dass `fuer` existiert, legt ein `Geschenk` an, speichert und **gibt es zurück**.
5. `auslosen(ausnahmen=None, rng=None)` – nutzt `auslosung.auslosen` auf den Namen der Personen, speichert das Ergebnis in `self.zuordnung` und gibt es zurück.
6. `speichern(pfad)` und `@classmethod laden(pfad)` – benutzen das Modul `speicher`. `laden` baut eine Runde: Personen über `person_hinzufuegen`, Geschenke und Zuordnung direkt setzen. Fehlt die Datei → leere Runde.

## Prüfen
```bash
python kalender.py test 21
```

## Bonus
Ergänze eine Methode `empfaenger_von(name)`, die zurückgibt, wen `name` beschenkt (oder `None`, wenn noch nicht ausgelost).
