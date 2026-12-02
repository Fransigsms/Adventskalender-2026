from aufgabe import (
    celsius_zu_fahrenheit,
    mit_rabatt,
    plaetzchen_verteilen,
    rest_budget,
)


def test_rest_budget():
    assert rest_budget(50, 19.99, 10) == 20.01
    assert rest_budget(100, 30, 30) == 40


def test_mit_rabatt():
    assert mit_rabatt(80, 25) == 60.0
    assert mit_rabatt(19.99, 10) == 17.99


def test_plaetzchen_verteilen():
    assert plaetzchen_verteilen(17, 5) == (3, 2)
    assert plaetzchen_verteilen(24, 4) == (6, 0)


def test_celsius():
    assert celsius_zu_fahrenheit(0) == 32
    assert celsius_zu_fahrenheit(100) == 212
    assert celsius_zu_fahrenheit(-40) == -40
