import json

import pytest

from wichtel.models import Geschenk, Kind, Person
from wichtel.speicher import daten_zu_personen, lade, personen_zu_daten, speichere


def beispiel():
    anna = Person("Anna", budget=25)
    anna.wunsch_hinzufuegen("Buch")
    carla = Kind("Carla", 8)
    return [anna, carla], [Geschenk("Buch", 12.5, "Anna")], {"Anna": "Carla", "Carla": "Anna"}


def test_personen_roundtrip():
    personen, _, _ = beispiel()
    daten = personen_zu_daten(personen)
    assert [d["typ"] for d in daten] == ["person", "kind"]
    neu = daten_zu_personen(daten)
    assert [type(p) for p in neu] == [Person, Kind]
    assert neu[0].wuensche == ["Buch"]
    assert neu[1].alter == 8


def test_unbekannter_typ():
    with pytest.raises(ValueError):
        daten_zu_personen([{"typ": "elf", "name": "Eli"}])


def test_speichern_und_laden(tmp_path):
    pfad = tmp_path / "runde.json"
    personen, geschenke, zuordnung = beispiel()
    speichere(pfad, personen, geschenke, zuordnung)
    p2, g2, z2 = lade(pfad)
    assert [(type(p), p.name) for p in p2] == [(Person, "Anna"), (Kind, "Carla")]
    assert g2 == geschenke
    assert z2 == zuordnung


def test_dateiformat(tmp_path):
    pfad = tmp_path / "runde.json"
    personen, geschenke, _ = beispiel()
    speichere(pfad, personen, geschenke)
    inhalt = json.loads(pfad.read_text(encoding="utf-8"))
    assert set(inhalt) == {"personen", "geschenke", "zuordnung"}
    assert inhalt["zuordnung"] == {}
    assert inhalt["geschenke"] == [{"name": "Buch", "preis": 12.5, "fuer": "Anna"}]


def test_laden_ohne_datei(tmp_path):
    assert lade(tmp_path / "nix.json") == ([], [], {})
