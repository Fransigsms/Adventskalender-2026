from aufgabe import bereinige, initialen, ist_weihnachtlich, titel


def test_titel():
    assert titel("Anna") == "=== Wunschzettel von Anna ==="


def test_initialen():
    assert initialen("Anna Maria Müller") == "AMM"
    assert initialen("till kionka") == "TK"


def test_ist_weihnachtlich():
    assert ist_weihnachtlich("Frohe Weihnachten!") is True
    assert ist_weihnachtlich("WEIHNACHTSMARKT") is True
    assert ist_weihnachtlich("Ostern") is False


def test_bereinige():
    assert bereinige("  frohe   weihnachten ") == "Frohe Weihnachten"
    assert bereinige("anna") == "Anna"
