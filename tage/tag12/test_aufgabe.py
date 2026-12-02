from aufgabe import haenge_an, lade_liste, speichere_liste, zeilen_zaehlen


def test_speichern_und_laden(tmp_path):
    pfad = tmp_path / "wunsch.txt"
    speichere_liste(pfad, ["Bücher", "Lego", "Äpfel"])
    assert lade_liste(pfad) == ["Bücher", "Lego", "Äpfel"]
    assert pfad.read_text(encoding="utf-8") == "Bücher\nLego\nÄpfel\n"


def test_laden_ohne_datei(tmp_path):
    assert lade_liste(tmp_path / "gibt_es_nicht.txt") == []


def test_ueberschreiben(tmp_path):
    pfad = tmp_path / "w.txt"
    speichere_liste(pfad, ["alt"])
    speichere_liste(pfad, ["neu"])
    assert lade_liste(pfad) == ["neu"]


def test_haenge_an(tmp_path):
    pfad = tmp_path / "w.txt"
    haenge_an(pfad, "eins")
    haenge_an(pfad, "zwei")
    assert lade_liste(pfad) == ["eins", "zwei"]


def test_zeilen_zaehlen(tmp_path):
    pfad = tmp_path / "w.txt"
    assert zeilen_zaehlen(pfad) == 0
    speichere_liste(pfad, ["a", "b", "c"])
    assert zeilen_zaehlen(pfad) == 3
