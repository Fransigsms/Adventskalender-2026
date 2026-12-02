"""Datenmodelle: Person, Geschenk, Kind. (Musterlösung)"""
from dataclasses import asdict, dataclass


class Person:
    def __init__(self, name, budget=20.0):
        self.name = name
        self.budget = budget
        self.wuensche = []

    def wunsch_hinzufuegen(self, wunsch):
        if wunsch in self.wuensche:
            return False
        self.wuensche.append(wunsch)
        return True

    def budget_limit(self):
        return self.budget

    def als_dict(self):
        return {
            "typ": "person",
            "name": self.name,
            "budget": self.budget,
            "wuensche": list(self.wuensche),
        }

    @classmethod
    def aus_dict(cls, daten):
        person = cls(daten["name"], daten["budget"])
        person.wuensche = list(daten["wuensche"])
        return person

    def __str__(self):
        anzahl = len(self.wuensche)
        wort = "Wunsch" if anzahl == 1 else "Wünsche"
        return f"{self.name} ({anzahl} {wort})"


@dataclass
class Geschenk:
    name: str
    preis: float
    fuer: str

    def __post_init__(self):
        if self.preis < 0:
            raise ValueError("Der Preis darf nicht negativ sein.")

    def als_dict(self):
        return asdict(self)

    @classmethod
    def aus_dict(cls, daten):
        return cls(**daten)


class Kind(Person):
    MAX_BUDGET = 15.0

    def __init__(self, name, alter, budget=10.0):
        super().__init__(name, budget)
        self.alter = alter

    def budget_limit(self):
        return min(self.budget, self.MAX_BUDGET)

    def als_dict(self):
        daten = super().als_dict()
        daten["typ"] = "kind"
        daten["alter"] = self.alter
        return daten

    @classmethod
    def aus_dict(cls, daten):
        kind = cls(daten["name"], daten["alter"], daten["budget"])
        kind.wuensche = list(daten["wuensche"])
        return kind

    def __str__(self):
        return f"{self.name} (Kind, {self.alter} Jahre)"
