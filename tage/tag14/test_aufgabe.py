import random
from datetime import date

from aufgabe import (
    adventssonntage,
    haeufigstes,
    tage_bis_weihnachten,
    wochentag_name,
    zufaelliges_geschenk,
)


def test_tage_bis_weihnachten():
    assert tage_bis_weihnachten(date(2026, 12, 1)) == 24
    assert tage_bis_weihnachten(date(2026, 12, 25)) == 0
    assert tage_bis_weihnachten(date(2026, 12, 26)) == 364
    assert tage_bis_weihnachten(date(2027, 1, 1)) == 358


def test_wochentag_name():
    assert wochentag_name(date(2026, 12, 24)) == "Donnerstag"
    assert wochentag_name(date(2026, 12, 20)) == "Sonntag"
    assert wochentag_name(date(2026, 12, 21)) == "Montag"


def test_adventssonntage():
    assert adventssonntage(2026) == [
        date(2026, 11, 29),
        date(2026, 12, 6),
        date(2026, 12, 13),
        date(2026, 12, 20),
    ]
    # 2023: Heiligabend ist ein Sonntag und damit 4. Advent
    assert adventssonntage(2023)[-1] == date(2023, 12, 24)


def test_zufaelliges_geschenk():
    geschenke = ["Buch", "Lego", "Tee"]
    assert zufaelliges_geschenk(geschenke, random.Random(1)) == random.Random(1).choice(geschenke)


def test_haeufigstes():
    assert haeufigstes(["a", "b", "b", "c"]) == "b"
    assert haeufigstes([]) is None
