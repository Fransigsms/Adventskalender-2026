# 🕯️ Tag 16 – Klassen II: Geschenke & `@dataclass`

⏱️ ca. 30 Minuten · Vorwissen: Tag 15

## Heute lernst du
- `@dataclass` – Klassen für reine Daten ohne Schreibarbeit
- Daten prüfen in `__post_init__`
- Objekte ↔ Dictionaries umwandeln (damit sie in JSON passen – Tag 13!)
- `@classmethod` – eine Methode, die zur *Klasse* gehört (z. B. als alternativer Konstruktor)

## Die Lektion
```python
from dataclasses import dataclass, asdict

@dataclass
class Plaetzchen:
    sorte: str
    anzahl: int = 12        # Felder mit Typ-Hinweis, optional mit Standardwert

    def __post_init__(self):                 # läuft direkt nach dem Erzeugen
        if self.anzahl < 0:
            raise ValueError("Anzahl darf nicht negativ sein.")

p = Plaetzchen("Vanillekipferl")
print(p)                       # Plaetzchen(sorte='Vanillekipferl', anzahl=12)
print(p == Plaetzchen("Vanillekipferl", 12))   # True – Vergleich gibt's gratis
print(asdict(p))               # {'sorte': 'Vanillekipferl', 'anzahl': 12}
```
Ein `@classmethod` bekommt statt `self` die Klasse `cls`:
```python
    @classmethod
    def aus_dict(cls, daten):
        return cls(**daten)    # **daten entpackt das Dict in benannte Argumente
```

## Deine Aufgabe (`projekt/wichtel/models.py`)
1. **`Geschenk`** als `@dataclass` mit den Feldern `name: str`, `preis: float`, `fuer: str` (der Name des Empfängers).
   Ist `preis < 0` → `ValueError` (`__post_init__`).
2. `Geschenk.als_dict()` → `{"name": ..., "preis": ..., "fuer": ...}` und `Geschenk.aus_dict(daten)` als `@classmethod`.
3. In **`Person`**: `als_dict()` →
   `{"typ": "person", "name": ..., "budget": ..., "wuensche": [...]}` (die Wunschliste *kopieren*: `list(...)`) und die `@classmethod` `aus_dict(daten)`, die daraus wieder eine `Person` baut.

Das Feld `"typ"` brauchen wir später, damit beim Laden klar ist, ob es eine `Person` oder ein `Kind` war.

## Prüfen
```bash
python kalender.py test 16
```

## Bonus
Probiere `@dataclass(frozen=True)` aus – was passiert beim Ändern eines Feldes?
