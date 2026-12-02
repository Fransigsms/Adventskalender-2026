import pytest

from aufgabe import (
    aus_json_text,
    gesamtwert_aus_datei,
    lade_json,
    speichere_json,
    zu_json_text,
)


def test_text_roundtrip():
    daten = {"name": "Jürgen", "wuensche": ["Buch", "Lego"], "budget": 25.5}
    text = zu_json_text(daten)
    assert "Jürgen" in text          # Umlaute bleiben lesbar
    assert "\n  " in text            # eingerückt
    assert aus_json_text(text) == daten


def test_datei_roundtrip(tmp_path):
    pfad = tmp_path / "d.json"
    speichere_json(pfad, {"a": [1, 2, 3], "b": "ö"})
    assert lade_json(pfad) == {"a": [1, 2, 3], "b": "ö"}
    assert "ö" in pfad.read_text(encoding="utf-8")


def test_fehlende_datei(tmp_path):
    assert lade_json(tmp_path / "nix.json") is None
    assert lade_json(tmp_path / "nix.json", standard=[]) == []


def test_kaputte_datei(tmp_path):
    pfad = tmp_path / "kaputt.json"
    pfad.write_text("{das ist kein json", encoding="utf-8")
    with pytest.raises(ValueError, match="Kaputte JSON-Datei"):
        lade_json(pfad)


def test_gesamtwert(tmp_path):
    pfad = tmp_path / "g.json"
    assert gesamtwert_aus_datei(pfad) == 0
    speichere_json(pfad, {"Buch": 12.5, "Lego": 40})
    assert gesamtwert_aus_datei(pfad) == 52.5
