import pytest

from wichtel.cli import main
from wichtel.models import Kind
from wichtel.runde import Wichtelrunde


@pytest.fixture
def datei(tmp_path):
    return str(tmp_path / "w.json")


def lauf(datei, *args):
    return main(["--datei", datei, *args])


def test_person_hinzufuegen(datei, capsys):
    assert lauf(datei, "person", "Anna", "--budget", "25") == 0
    assert "Person Anna hinzugefügt." in capsys.readouterr().out
    runde = Wichtelrunde.laden(datei)
    assert runde.person("Anna").budget == 25


def test_kind_hinzufuegen(datei):
    assert lauf(datei, "person", "Carla", "--kind", "8") == 0
    carla = Wichtelrunde.laden(datei).person("Carla")
    assert isinstance(carla, Kind) and carla.alter == 8 and carla.budget == 10.0


def test_doppelte_person_ist_fehler(datei, capsys):
    lauf(datei, "person", "Anna")
    assert lauf(datei, "person", "Anna") == 1
    assert capsys.readouterr().err.startswith("Fehler:")


def test_geschenk(datei, capsys):
    lauf(datei, "person", "Anna")
    capsys.readouterr()
    assert lauf(datei, "geschenk", "Buch", "12.5", "Anna") == 0
    assert "Geschenk Buch (12.50 €) für Anna notiert." in capsys.readouterr().out
    assert len(Wichtelrunde.laden(datei).geschenke) == 1


def test_geschenk_fuer_unbekannte_person(datei, capsys):
    assert lauf(datei, "geschenk", "Buch", "5", "Zoe") == 1
    assert "Fehler:" in capsys.readouterr().err


def test_auslosen(datei, capsys):
    for name in ("Anna", "Ben", "Carla"):
        lauf(datei, "person", name)
    capsys.readouterr()
    assert lauf(datei, "auslosen", "--seed", "1") == 0
    assert "Auslosung fertig" in capsys.readouterr().out
    assert len(Wichtelrunde.laden(datei).zuordnung) == 3


def test_auslosen_mit_seed_ist_wiederholbar(datei):
    for name in ("Anna", "Ben", "Carla", "Dora"):
        lauf(datei, "person", name)
    lauf(datei, "auslosen", "--seed", "5")
    erste = Wichtelrunde.laden(datei).zuordnung
    lauf(datei, "auslosen", "--seed", "5")
    assert Wichtelrunde.laden(datei).zuordnung == erste


def test_auslosen_zu_wenig_personen(datei, capsys):
    lauf(datei, "person", "Anna")
    assert lauf(datei, "auslosen") == 1
    assert "Fehler:" in capsys.readouterr().err


def test_bericht(datei, capsys):
    lauf(datei, "person", "Anna", "--budget", "20")
    lauf(datei, "geschenk", "Buch", "25", "Anna")
    capsys.readouterr()
    assert lauf(datei, "bericht") == 0
    ausgabe = capsys.readouterr().out
    assert "Anna: 25.00 € von 20.00 € ⚠" in ausgabe
    assert "Gesamt: 25.00 €" in ausgabe


def test_ohne_befehl_ist_fehler(datei):
    with pytest.raises(SystemExit):
        main(["--datei", datei])
