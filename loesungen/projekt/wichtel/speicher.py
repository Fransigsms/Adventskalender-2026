"""Speichern & Laden als JSON (Musterlösung)."""
import json
from pathlib import Path

from wichtel.models import Geschenk, Kind, Person

TYPEN = {"person": Person, "kind": Kind}


def personen_zu_daten(personen):
    return [p.als_dict() for p in personen]


def daten_zu_personen(daten):
    personen = []
    for eintrag in daten:
        klasse = TYPEN.get(eintrag.get("typ"))
        if klasse is None:
            raise ValueError(f"Unbekannter Personen-Typ: {eintrag.get('typ')}")
        personen.append(klasse.aus_dict(eintrag))
    return personen


def speichere(pfad, personen, geschenke, zuordnung=None):
    inhalt = {
        "personen": personen_zu_daten(personen),
        "geschenke": [g.als_dict() for g in geschenke],
        "zuordnung": dict(zuordnung or {}),
    }
    with open(pfad, "w", encoding="utf-8") as datei:
        json.dump(inhalt, datei, indent=2, ensure_ascii=False)


def lade(pfad):
    pfad = Path(pfad)
    if not pfad.exists():
        return [], [], {}
    try:
        inhalt = json.loads(pfad.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        raise ValueError(f"Kaputte Datei: {pfad}") from None
    personen = daten_zu_personen(inhalt.get("personen", []))
    geschenke = [Geschenk.aus_dict(g) for g in inhalt.get("geschenke", [])]
    return personen, geschenke, inhalt.get("zuordnung", {})
