from wichtel.bericht import bericht
from wichtel.models import Kind, Person
from wichtel.runde import Wichtelrunde


def test_leere_runde():
    assert bericht(Wichtelrunde()) == "=== Wichtel-Bericht ===\nGesamt: 0.00 €"


def test_bericht_komplett():
    r = Wichtelrunde()
    r.person_hinzufuegen(Person("Ben", budget=50))
    r.person_hinzufuegen(Person("Anna", budget=20))
    r.person_hinzufuegen(Kind("Carla", 6, budget=100))
    r.person_hinzufuegen(Person("Dieter"))
    r.geschenk_hinzufuegen("Buch", 12.5, "Anna")
    r.geschenk_hinzufuegen("Tee", 22.5, "Anna")
    r.geschenk_hinzufuegen("Lego", 40, "Ben")
    r.geschenk_hinzufuegen("Puppe", 10, "Carla")
    assert bericht(r).split("\n") == [
        "=== Wichtel-Bericht ===",
        "Anna: 35.00 € von 20.00 € ⚠",
        "Ben: 40.00 € von 50.00 €",
        "Carla: 10.00 € von 15.00 €",
        "Dieter: 0.00 € von 20.00 €",
        "Gesamt: 85.00 €",
    ]


def test_genau_am_limit_ist_kein_alarm():
    r = Wichtelrunde()
    r.person_hinzufuegen(Person("Anna", budget=20))
    r.geschenk_hinzufuegen("Buch", 20, "Anna")
    assert "⚠" not in bericht(r)
