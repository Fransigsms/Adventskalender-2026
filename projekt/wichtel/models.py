"""Datenmodelle: Person, Geschenk, Kind.

Tag 15: Person
Tag 16: Geschenk (+ als_dict/aus_dict)
Tag 17: Kind (Vererbung)
"""


class Person:
    """Eine Teilnehmerin / ein Teilnehmer der Wichtelrunde. (Tag 15)

    Attribute:  name, budget (Standard 20.0), wuensche (eigene, leere Liste)
    Methoden:   wunsch_hinzufuegen(wunsch) -> True wenn neu, False wenn schon vorhanden
                __str__ -> "Anna (0 Wünsche)", "Anna (1 Wunsch)", "Anna (2 Wünsche)"
    Tag 16:     als_dict() / aus_dict(daten)  (siehe tage/tag16/README.md)
    Tag 17:     budget_limit()                (siehe tage/tag17/README.md)
    """

    def __init__(self, name, budget=20.0):
        # TODO (Tag 15)
        raise NotImplementedError

    def wunsch_hinzufuegen(self, wunsch):
        # TODO (Tag 15)
        raise NotImplementedError

    def __str__(self):
        # TODO (Tag 15)
        raise NotImplementedError

    def budget_limit(self):
        # TODO (Tag 17)
        raise NotImplementedError

    def als_dict(self):
        # TODO (Tag 16)
        raise NotImplementedError

    @classmethod
    def aus_dict(cls, daten):
        # TODO (Tag 16)
        raise NotImplementedError


class Geschenk:
    """Ein Geschenk. (Tag 16) -> als @dataclass mit name, preis, fuer.

    - preis < 0  -> ValueError
    - als_dict() / aus_dict(daten)
    """

    # TODO (Tag 16)


class Kind(Person):
    """Ein Kind. (Tag 17) -> erbt von Person, hat zusätzlich `alter`."""

    # TODO (Tag 17)
