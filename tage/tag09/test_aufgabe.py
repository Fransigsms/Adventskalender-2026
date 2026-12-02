from aufgabe import (
    anzahl_verschiedener,
    gemeinsame_wuensche,
    nur_bei_einem,
    paare_bilden,
    tausche,
)


def test_gemeinsame():
    assert gemeinsame_wuensche(["Buch", "Lego", "Tee"], ["Tee", "Schal", "Buch"]) == ["Buch", "Tee"]
    assert gemeinsame_wuensche([], ["a"]) == []


def test_nur_bei_einem():
    assert nur_bei_einem(["Buch", "Lego"], ["Lego", "Schal"]) == ["Buch", "Schal"]


def test_anzahl_verschiedener():
    assert anzahl_verschiedener([1, 1, 2, 3, 3]) == 3
    assert anzahl_verschiedener([]) == 0


def test_tausche():
    assert tausche(("a", "b")) == ("b", "a")


def test_paare_bilden():
    assert paare_bilden(["Anna", "Ben"], ["Buch", "Lego"]) == [("Anna", "Buch"), ("Ben", "Lego")]
