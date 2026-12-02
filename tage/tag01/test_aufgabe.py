from aufgabe import begruessung, kerzen_text


def test_begruessung():
    assert begruessung("Anna") == "Hallo Anna! Frohe Adventszeit!"
    assert begruessung("Ben") == "Hallo Ben! Frohe Adventszeit!"


def test_kerzen_text():
    assert kerzen_text(3) == "Es brennen 3 Kerzen."
    assert kerzen_text(4) == "Es brennen 4 Kerzen."
