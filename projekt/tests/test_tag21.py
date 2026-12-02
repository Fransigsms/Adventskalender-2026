import random

import pytest

from wichtel.models import Geschenk, Kind, Person
from wichtel.runde import Wichtelrunde


def runde_mit_drei():
    r = Wichtelrunde()
    for name in ("Anna", "Ben", "Carla"):
        r.person_hinzufuegen(Person(name))
    return r


def test_leere_runde():
    r = Wichtelrunde()
    assert r.personen == {} and r.geschenke == [] and r.zuordnung == {}


def test_person_hinzufuegen_und_finden():
    r = runde_mit_drei()
    assert list(r.personen) == ["Anna", "Ben", "Carla"]
    assert r.person("Ben").name == "Ben"


def test_doppelte_person():
    r = runde_mit_drei()
    with pytest.raises(ValueError):
        r.person_hinzufuegen(Person("Anna"))


def test_unbekannte_person():
    with pytest.raises(ValueError, match="Unbekannte Person: Zoe"):
        runde_mit_drei().person("Zoe")


def test_geschenk_hinzufuegen():
    r = runde_mit_drei()
    g = r.geschenk_hinzufuegen("Buch", 12.5, "Anna")
    assert g == Geschenk("Buch", 12.5, "Anna")
    assert r.geschenke == [g]


def test_geschenk_fuer_unbekannte_person():
    with pytest.raises(ValueError):
        runde_mit_drei().geschenk_hinzufuegen("Buch", 5, "Zoe")


def test_auslosen_speichert_ergebnis():
    r = runde_mit_drei()
    ergebnis = r.auslosen(rng=random.Random(3))
    assert r.zuordnung == ergebnis
    assert set(ergebnis) == {"Anna", "Ben", "Carla"}
    assert all(g != e for g, e in ergebnis.items())


def test_auslosen_mit_ausnahmen():
    r = runde_mit_drei()
    for seed in range(20):
        ergebnis = r.auslosen(ausnahmen={("Anna", "Ben")}, rng=random.Random(seed))
        assert ergebnis["Anna"] != "Ben"


def test_auslosen_zu_wenig_personen():
    r = Wichtelrunde()
    r.person_hinzufuegen(Person("Anna"))
    with pytest.raises(ValueError):
        r.auslosen()


def test_speichern_und_laden(tmp_path):
    pfad = tmp_path / "r.json"
    r = runde_mit_drei()
    r.person_hinzufuegen(Kind("Dora", 7))
    r.geschenk_hinzufuegen("Buch", 12.5, "Anna")
    r.auslosen(rng=random.Random(1))
    r.speichern(pfad)

    neu = Wichtelrunde.laden(pfad)
    assert list(neu.personen) == ["Anna", "Ben", "Carla", "Dora"]
    assert isinstance(neu.personen["Dora"], Kind)
    assert neu.geschenke == r.geschenke
    assert neu.zuordnung == r.zuordnung


def test_laden_ohne_datei(tmp_path):
    neu = Wichtelrunde.laden(tmp_path / "nix.json")
    assert neu.personen == {} and neu.geschenke == [] and neu.zuordnung == {}
