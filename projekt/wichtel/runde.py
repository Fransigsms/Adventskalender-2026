"""Die Wichtelrunde: bündelt Personen, Geschenke und Auslosung (Tag 21)."""
from wichtel import auslosung, speicher
from wichtel.models import Geschenk, Kind, Person  # noqa: F401  (Kind/Person ggf. nötig)


class Wichtelrunde:
    """Attribute: personen (Dict name -> Person), geschenke (Liste), zuordnung (Dict)."""

    def __init__(self):
        # TODO (Tag 21)
        raise NotImplementedError

    def person(self, name):
        """Person mit diesem Namen – sonst ValueError("Unbekannte Person: <name>")."""
        # TODO (Tag 21)
        raise NotImplementedError

    def person_hinzufuegen(self, person):
        """Fügt hinzu. Gibt es den Namen schon -> ValueError."""
        # TODO (Tag 21)
        raise NotImplementedError

    def geschenk_hinzufuegen(self, name, preis, fuer):
        """Legt ein Geschenk an (fuer muss existieren, sonst ValueError). Gibt das Geschenk zurück."""
        # TODO (Tag 21)
        raise NotImplementedError

    def auslosen(self, ausnahmen=None, rng=None):
        """Lost aus, speichert das Ergebnis in self.zuordnung und gibt es zurück."""
        # TODO (Tag 21)
        raise NotImplementedError

    def speichern(self, pfad):
        # TODO (Tag 21)
        raise NotImplementedError

    @classmethod
    def laden(cls, pfad):
        """Lädt eine Runde aus der Datei (fehlt sie -> leere Runde)."""
        # TODO (Tag 21)
        raise NotImplementedError
