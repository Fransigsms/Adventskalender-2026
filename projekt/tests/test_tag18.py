import random

import pytest

from wichtel.auslosung import auslosen

NAMEN = ["Anna", "Ben", "Carla", "Dieter", "Emma"]


def pruefe_gueltig(ergebnis, namen):
    assert set(ergebnis) == set(namen)             # jeder beschenkt
    assert set(ergebnis.values()) == set(namen)    # jeder wird beschenkt (genau einmal)
    assert all(geber != empf for geber, empf in ergebnis.items())


def test_gueltige_auslosung():
    for seed in range(50):
        pruefe_gueltig(auslosen(NAMEN, rng=random.Random(seed)), NAMEN)


def test_ohne_rng_funktioniert():
    pruefe_gueltig(auslosen(NAMEN), NAMEN)


def test_wiederholbar_mit_seed():
    assert auslosen(NAMEN, rng=random.Random(7)) == auslosen(NAMEN, rng=random.Random(7))


def test_zwei_personen():
    assert auslosen(["Anna", "Ben"]) == {"Anna": "Ben", "Ben": "Anna"}


def test_ausnahmen():
    ausnahmen = {("Anna", "Ben"), ("Ben", "Anna")}
    for seed in range(50):
        ergebnis = auslosen(NAMEN, ausnahmen=ausnahmen, rng=random.Random(seed))
        pruefe_gueltig(ergebnis, NAMEN)
        assert ergebnis["Anna"] != "Ben" and ergebnis["Ben"] != "Anna"


def test_eingabe_bleibt_unveraendert():
    namen = list(NAMEN)
    auslosen(namen, rng=random.Random(1))
    assert namen == NAMEN


def test_zu_wenig_personen():
    with pytest.raises(ValueError):
        auslosen(["Anna"])
    with pytest.raises(ValueError):
        auslosen([])


def test_doppelte_namen():
    with pytest.raises(ValueError):
        auslosen(["Anna", "Anna", "Ben"])


def test_unmoegliche_auslosung():
    with pytest.raises(ValueError):
        auslosen(["Anna", "Ben"], ausnahmen={("Anna", "Ben")})
