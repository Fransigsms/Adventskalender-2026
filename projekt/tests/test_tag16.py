import dataclasses

import pytest

from wichtel.models import Geschenk, Person


def test_geschenk_ist_dataclass():
    assert dataclasses.is_dataclass(Geschenk)


def test_geschenk_felder_und_gleichheit():
    g = Geschenk("Buch", 12.5, "Anna")
    assert (g.name, g.preis, g.fuer) == ("Buch", 12.5, "Anna")
    assert g == Geschenk("Buch", 12.5, "Anna")
    assert g != Geschenk("Buch", 13, "Anna")


def test_negativer_preis():
    with pytest.raises(ValueError):
        Geschenk("Buch", -1, "Anna")


def test_geschenk_dict_roundtrip():
    g = Geschenk("Buch", 12.5, "Anna")
    assert g.als_dict() == {"name": "Buch", "preis": 12.5, "fuer": "Anna"}
    assert Geschenk.aus_dict(g.als_dict()) == g


def test_person_als_dict():
    p = Person("Anna", budget=25)
    p.wunsch_hinzufuegen("Buch")
    assert p.als_dict() == {"typ": "person", "name": "Anna", "budget": 25, "wuensche": ["Buch"]}


def test_person_dict_roundtrip():
    p = Person("Anna", budget=25)
    p.wunsch_hinzufuegen("Buch")
    neu = Person.aus_dict(p.als_dict())
    assert isinstance(neu, Person)
    assert (neu.name, neu.budget, neu.wuensche) == ("Anna", 25, ["Buch"])
    assert neu.wuensche is not p.wuensche
