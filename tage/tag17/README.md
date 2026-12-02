# 🕯️ Tag 17 – Vererbung: das `Kind`

⏱️ ca. 30 Minuten · Vorwissen: Tag 15–16

## Heute lernst du
- **Vererbung**: eine Klasse übernimmt alles von einer anderen und ergänzt/ändert nur Unterschiede
- `super()` – die Methode der Elternklasse aufrufen
- Methoden **überschreiben**
- `isinstance()`

## Die Lektion
```python
class Tier:
    def __init__(self, name):
        self.name = name
    def laut(self):
        return "..."
    def __str__(self):
        return f"{self.name} sagt {self.laut()}"

class Rentier(Tier):                 # Rentier erbt von Tier
    def __init__(self, name, nase_rot=False):
        super().__init__(name)       # Elternteil kümmert sich um name
        self.nase_rot = nase_rot
    def laut(self):                  # überschreibt Tier.laut
        return "Brumm"

r = Rentier("Rudolf", True)
print(r)                             # Rudolf sagt Brumm
print(isinstance(r, Tier))           # True – ein Rentier IST ein Tier
```
Der Vorteil: Überall, wo ein `Tier` erwartet wird, funktioniert auch ein `Rentier`. In unserer Werkstatt kann eine `Wichtelrunde` später `Person`en **und** `Kind`er verwalten, ohne den Unterschied zu kennen!

## Deine Aufgabe (`projekt/wichtel/models.py`)
1. `Person.budget_limit()` → gibt einfach `self.budget` zurück.
2. Neue Klasse **`Kind(Person)`**:
   - `__init__(self, name, alter, budget=10.0)` – ruft `super().__init__` auf und speichert `alter`.
   - `budget_limit()` – überschreibt: höchstens **15.0** (`min(self.budget, 15.0)`). Kinder sollen nicht zu viel bekommen.
   - `__str__` → `"Carla (Kind, 8 Jahre)"`.
   - `als_dict()` – ruft `super().als_dict()` auf, setzt `"typ"` auf `"kind"` und ergänzt `"alter"`.
   - `aus_dict(daten)` als `@classmethod` – `Person.aus_dict` passt hier nicht, weil `__init__` ein Argument mehr hat (`alter`)!

## Prüfen
```bash
python kalender.py test 17
```

## Bonus
Lege eine Klasse `Erwachsener(Person)` an, die ein Mindestbudget von 25 € erzwingt.
