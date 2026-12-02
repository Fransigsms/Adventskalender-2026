"""Tag 19 – Beispiel für eigene Tests (Musterlösung)."""
from wichtel.budget import gesamt_kosten, kosten_pro_person, ueber_budget
from wichtel.models import Geschenk, Person


def test_gesamt_kosten_leer():
    assert gesamt_kosten([]) == 0


def test_kosten_pro_person_summiert_mehrere_geschenke():
    geschenke = [Geschenk("A", 5, "Anna"), Geschenk("B", 7, "Anna")]
    assert kosten_pro_person(geschenke) == {"Anna": 12}


def test_genau_am_limit_ist_nicht_ueber_budget():
    personen = [Person("Anna", budget=10)]
    assert ueber_budget(personen, [Geschenk("A", 10, "Anna")]) == []
    assert ueber_budget(personen, [Geschenk("A", 10.01, "Anna")]) == ["Anna"]
