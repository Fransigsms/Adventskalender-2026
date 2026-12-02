"""Die Wichtelrunde (Musterlösung)."""
from wichtel import auslosung, speicher
from wichtel.models import Geschenk


class Wichtelrunde:
    def __init__(self):
        self.personen = {}
        self.geschenke = []
        self.zuordnung = {}

    def person(self, name):
        try:
            return self.personen[name]
        except KeyError:
            raise ValueError(f"Unbekannte Person: {name}") from None

    def person_hinzufuegen(self, person):
        if person.name in self.personen:
            raise ValueError(f"{person.name} gibt es schon.")
        self.personen[person.name] = person

    def geschenk_hinzufuegen(self, name, preis, fuer):
        self.person(fuer)  # wirft ValueError, falls unbekannt
        geschenk = Geschenk(name, preis, fuer)
        self.geschenke.append(geschenk)
        return geschenk

    def auslosen(self, ausnahmen=None, rng=None):
        self.zuordnung = auslosung.auslosen(list(self.personen), ausnahmen=ausnahmen, rng=rng)
        return self.zuordnung

    def speichern(self, pfad):
        speicher.speichere(pfad, list(self.personen.values()), self.geschenke, self.zuordnung)

    @classmethod
    def laden(cls, pfad):
        runde = cls()
        personen, geschenke, zuordnung = speicher.lade(pfad)
        for person in personen:
            runde.person_hinzufuegen(person)
        runde.geschenke = geschenke
        runde.zuordnung = zuordnung
        return runde
