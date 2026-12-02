from aufgabe import countdown, summe_bis, tage_bis_verdoppelt, tannenbaum


def test_countdown():
    assert countdown(3) == [3, 2, 1]
    assert countdown(1) == [1]
    assert countdown(0) == []


def test_summe_bis():
    assert summe_bis(4) == 10
    assert summe_bis(100) == 5050
    assert summe_bis(0) == 0


def test_tage_bis_verdoppelt():
    assert tage_bis_verdoppelt(1, 8) == 3
    assert tage_bis_verdoppelt(5, 5) == 0
    assert tage_bis_verdoppelt(3, 20) == 3


def test_tannenbaum():
    assert tannenbaum(3) == "  *\n ***\n*****"
    assert tannenbaum(1) == "*"
    assert tannenbaum(0) == ""
