from aufgabe import (
    grossbuchstaben,
    lange_woerter,
    nach_preis_sortiert,
    nur_gerade,
    preise_dict,
    quadrate,
)


def test_quadrate():
    assert quadrate(4) == [1, 4, 9, 16]
    assert quadrate(0) == []


def test_nur_gerade():
    assert nur_gerade([1, 2, 3, 4, 6, 7]) == [2, 4, 6]


def test_grossbuchstaben():
    assert grossbuchstaben(["ho", "ho"]) == ["HO", "HO"]


def test_nach_preis_sortiert():
    paare = [("Buch", 12), ("Tee", 6), ("Lego", 40)]
    assert nach_preis_sortiert(paare) == [("Lego", 40), ("Buch", 12), ("Tee", 6)]
    assert paare[0] == ("Buch", 12)  # Original unverändert


def test_preise_dict():
    assert preise_dict([("Buch", 12), ("Tee", 6)]) == {"Buch": 12, "Tee": 6}


def test_lange_woerter():
    assert lange_woerter("Stille Nacht heilige Nacht", 7) == ["heilige"]
    assert lange_woerter("Oh du fröhliche", 3) == ["fröhliche"]
