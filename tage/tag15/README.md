# 🕯️ Tag 15 – Klassen I: Die erste `Person`

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–14 · 🛠️ **Ab heute baust du die Wichtel-Werkstatt!**

## Das Projekt
In den nächsten 10 Tagen entsteht Schritt für Schritt dein eigenes Programm:
eine **Wichtel-Verwaltung** für die Kommandozeile. Am Ende kannst du Personen anlegen, Wünsche und Geschenke notieren, Wichtel auslosen, ein Budget prüfen und alles in einer Datei speichern:
```bash
python -m wichtel person Anna --budget 25
python -m wichtel auslosen
python -m wichtel bescherung
```
Der Code liegt im Ordner `projekt/wichtel/`. Jede Datei hat eine klare Aufgabe (so arbeiten echte Projekte!).

## Heute lernst du
- Was eine **Klasse** ist: ein Bauplan für Objekte, die Daten *und* Verhalten bündeln
- `__init__` (der Konstruktor), `self`, Attribute, Methoden
- `__str__` – wie ein Objekt als Text aussieht

## Die Lektion
```python
class Tannenbaum:
    def __init__(self, hoehe, geschmueckt=False):   # wird bei Tannenbaum(...) aufgerufen
        self.hoehe = hoehe                           # Attribute: Daten des Objekts
        self.geschmueckt = geschmueckt
        self.schmuck = []                            # jedes Objekt bekommt seine EIGENE Liste

    def schmuecken(self, teil):                      # Methode: Funktion, die zum Objekt gehört
        self.schmuck.append(teil)
        self.geschmueckt = True

    def __str__(self):                               # was print(baum) anzeigt
        return f"Baum, {self.hoehe} cm"

baum = Tannenbaum(180)           # ein Objekt (eine "Instanz") erzeugen
baum.schmuecken("Kugel")
print(baum.schmuck, baum)
```
- `self` ist das Objekt selbst; es steht immer als erster Parameter, wird aber beim Aufruf nicht übergeben.
- ⚠️ **Falle:** Schreibe nie `def __init__(self, liste=[])` – die Standard-Liste wird von *allen* Objekten geteilt! Lege sie im Körper an: `self.wuensche = []`.

## Deine Aufgabe
Öffne `projekt/wichtel/models.py` und baue die Klasse **`Person`** (nur die Teile mit „Tag 15“):
1. `__init__(self, name, budget=20.0)` – speichert `name`, `budget` und eine eigene leere Liste `wuensche`.
2. `wunsch_hinzufuegen(self, wunsch)` – hängt den Wunsch an, wenn er noch fehlt → `True`; sonst `False`.
3. `__str__` → `"Anna (0 Wünsche)"`, `"Anna (1 Wunsch)"`, `"Anna (2 Wünsche)"`.

Die anderen Methoden (`budget_limit`, `als_dict`, …) bleiben vorerst `raise NotImplementedError` – dafür sind spätere Tage da.

## Prüfen
```bash
python kalender.py test 15
```

## Bonus
Probiere in einer Python-Konsole: `from wichtel.models import Person` (im Ordner `projekt/` starten), erzeuge Personen und rufe Methoden auf.
