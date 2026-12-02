from aufgabe import bescherung_text, jingle_bells, kategorie, kerzen_status


def test_kategorie():
    assert kategorie(5) == "Kind"
    assert kategorie(12) == "Kind"
    assert kategorie(13) == "Jugendlich"
    assert kategorie(17) == "Jugendlich"
    assert kategorie(18) == "Erwachsen"


def test_bescherung():
    assert bescherung_text(True) == "Geschenke!"
    assert bescherung_text(False) == "Kohle!"


def test_kerzen_status():
    assert kerzen_status(0) == "Keine Kerze brennt"
    assert kerzen_status(1) == "Eine Kerze brennt"
    assert kerzen_status(3) == "3 Kerzen brennen"
    assert kerzen_status(4) == "4 Kerzen brennen"
    assert kerzen_status(5) == "Zu viele Kerzen!"


def test_jingle_bells():
    assert jingle_bells(15) == "Jingle Bells"
    assert jingle_bells(30) == "Jingle Bells"
    assert jingle_bells(9) == "Jingle"
    assert jingle_bells(10) == "Bells"
    assert jingle_bells(7) == "7"
