from aufgabe import gesamtpreis, guenstiger_als, haeufigkeit, mit_rabatt, teuerstes

G = {"Buch": 12.5, "Lego": 40, "Schal": 15}


def test_gesamtpreis():
    assert gesamtpreis(G) == 67.5
    assert gesamtpreis({}) == 0


def test_teuerstes():
    assert teuerstes(G) == "Lego"
    assert teuerstes({}) is None


def test_mit_rabatt():
    neu = mit_rabatt(G, 10)
    assert neu == {"Buch": 11.25, "Lego": 36.0, "Schal": 13.5}
    assert G["Lego"] == 40  # Original unverändert


def test_haeufigkeit():
    assert haeufigkeit(["a", "b", "a"]) == {"a": 2, "b": 1}
    assert haeufigkeit([]) == {}


def test_guenstiger_als():
    assert guenstiger_als(G, 20) == ["Buch", "Schal"]
    assert guenstiger_als(G, 5) == []
