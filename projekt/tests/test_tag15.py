from wichtel.models import Person


def test_grunddaten():
    p = Person("Anna")
    assert p.name == "Anna"
    assert p.budget == 20.0
    assert p.wuensche == []


def test_eigenes_budget():
    assert Person("Ben", budget=35).budget == 35


def test_wunsch_hinzufuegen():
    p = Person("Anna")
    assert p.wunsch_hinzufuegen("Buch") is True
    assert p.wunsch_hinzufuegen("Buch") is False
    assert p.wunsch_hinzufuegen("Lego") is True
    assert p.wuensche == ["Buch", "Lego"]


def test_wunschlisten_sind_getrennt():
    a, b = Person("Anna"), Person("Ben")
    a.wunsch_hinzufuegen("Buch")
    assert b.wuensche == []


def test_str():
    p = Person("Anna")
    assert str(p) == "Anna (0 Wünsche)"
    p.wunsch_hinzufuegen("Buch")
    assert str(p) == "Anna (1 Wunsch)"
    p.wunsch_hinzufuegen("Lego")
    assert str(p) == "Anna (2 Wünsche)"
