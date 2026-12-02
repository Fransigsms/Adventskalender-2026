"""Speichern & Laden als JSON (Tag 20)."""


def personen_zu_daten(personen):
    """Liste von Personen -> Liste von Dicts (benutze person.als_dict())."""
    # TODO (Tag 20)
    raise NotImplementedError


def daten_zu_personen(daten):
    """Liste von Dicts -> Liste von Person/Kind (Feld "typ" entscheidet).
    Unbekannter Typ -> ValueError."""
    # TODO (Tag 20)
    raise NotImplementedError


def speichere(pfad, personen, geschenke, zuordnung=None):
    """Schreibt {"personen": [...], "geschenke": [...], "zuordnung": {...}} als JSON."""
    # TODO (Tag 20)
    raise NotImplementedError


def lade(pfad):
    """Gibt (personen, geschenke, zuordnung) zurück. Fehlt die Datei -> ([], [], {})."""
    # TODO (Tag 20)
    raise NotImplementedError
