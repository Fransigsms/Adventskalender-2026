import json
from pathlib import Path


def zu_json_text(daten):
    return json.dumps(daten, indent=2, ensure_ascii=False)


def aus_json_text(text):
    return json.loads(text)


def speichere_json(pfad, daten):
    with open(pfad, "w", encoding="utf-8") as datei:
        json.dump(daten, datei, indent=2, ensure_ascii=False)


def lade_json(pfad, standard=None):
    pfad = Path(pfad)
    if not pfad.exists():
        return standard
    try:
        with open(pfad, encoding="utf-8") as datei:
            return json.load(datei)
    except json.JSONDecodeError:
        raise ValueError(f"Kaputte JSON-Datei: {pfad}") from None


def gesamtwert_aus_datei(pfad):
    daten = lade_json(pfad, standard={})
    return sum(daten.values())
