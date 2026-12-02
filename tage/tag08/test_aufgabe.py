import pytest

from aufgabe import begruesse, statistik, summe, weihnachtskarte


def test_begruesse():
    assert begruesse("Anna") == "Hallo Anna!"
    assert begruesse("Anna", "Moin") == "Moin Anna!"
    assert begruesse(name="Ben", gruss="Hi") == "Hi Ben!"


def test_summe():
    assert summe() == 0
    assert summe(1, 2, 3) == 6
    assert summe(1.5, 2.5) == 4.0


def test_statistik():
    assert statistik([2, 4, 9]) == {"min": 2, "max": 9, "summe": 15, "mittel": 5.0}
    assert statistik([1, 2]) == {"min": 1, "max": 2, "summe": 3, "mittel": 1.5}
    assert statistik([1, 1, 2])["mittel"] == 1.33
    assert statistik([]) == {}


def test_weihnachtskarte():
    assert weihnachtskarte("Anna") == (
        "Liebe/r Anna, Frohe Weihnachten! Herzliche Grüße von dem Weihnachtsmann"
    )
    assert weihnachtskarte("Ben", "Anna", text="Gute Reise!") == (
        "Liebe/r Ben, Gute Reise! Herzliche Grüße von Anna"
    )


def test_text_muss_benannt_sein():
    with pytest.raises(TypeError):
        weihnachtskarte("Ben", "Anna", "Gute Reise!")
