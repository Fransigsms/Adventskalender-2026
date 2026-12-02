from aufgabe import (
    entfernen,
    hinzufuegen,
    jeden_zweiten,
    kuerzester_und_laengster,
    umgekehrt,
)


def test_hinzufuegen():
    liste = ["Buch"]
    assert hinzufuegen(liste, "Lego") is True
    assert hinzufuegen(liste, "Buch") is False
    assert liste == ["Buch", "Lego"]


def test_entfernen():
    liste = ["Buch", "Lego"]
    assert entfernen(liste, "Buch") is True
    assert entfernen(liste, "Auto") is False
    assert liste == ["Lego"]


def test_kuerzester_und_laengster():
    assert kuerzester_und_laengster(["Buch", "Fahrrad", "Tee"]) == ("Tee", "Fahrrad")


def test_jeden_zweiten():
    assert jeden_zweiten([1, 2, 3, 4, 5]) == [1, 3, 5]
    assert jeden_zweiten([]) == []


def test_umgekehrt():
    original = [1, 2, 3]
    assert umgekehrt(original) == [3, 2, 1]
    assert original == [1, 2, 3]
