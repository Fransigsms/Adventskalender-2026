import pytest

from aufgabe import hole, pruefe_alter, preis_parsen, sicher_int, sicher_teilen


def test_sicher_int():
    assert sicher_int("42") == 42
    assert sicher_int("abc") == 0
    assert sicher_int("abc", standard=-1) == -1


def test_sicher_teilen():
    assert sicher_teilen(10, 4) == 2.5
    assert sicher_teilen(1, 0) is None


def test_preis_parsen():
    assert preis_parsen("12,50 €") == 12.5
    assert preis_parsen("7") == 7.0
    assert preis_parsen("3,99") == 3.99
    assert preis_parsen("  5,5€ ") == 5.5


def test_preis_parsen_fehler():
    with pytest.raises(ValueError, match="Ungültiger Preis: gratis"):
        preis_parsen("gratis")


def test_pruefe_alter():
    assert pruefe_alter(10) == 10
    with pytest.raises(ValueError):
        pruefe_alter(-1)
    with pytest.raises(ValueError):
        pruefe_alter(151)


def test_hole():
    assert hole([1, 2, 3], 1) == 2
    assert hole([1, 2, 3], 9) is None
    assert hole([], 0, "leer") == "leer"
