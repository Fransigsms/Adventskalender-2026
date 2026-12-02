"""Tag 13 – JSON"""
import json
from pathlib import Path


def zu_json_text(daten):
    """Python -> JSON-Text (indent=2, Umlaute lesbar)."""
    # TODO
    return None


def aus_json_text(text):
    """JSON-Text -> Python."""
    # TODO
    return None


def speichere_json(pfad, daten):
    """Schreibt daten als lesbare JSON-Datei (UTF-8)."""
    # TODO
    return None


def lade_json(pfad, standard=None):
    """Lädt JSON. Fehlt die Datei -> standard. Kaputt -> ValueError('Kaputte JSON-Datei: <pfad>')."""
    # TODO
    return None


def gesamtwert_aus_datei(pfad):
    """Datei mit {'Buch': 12.5, ...} -> Summe der Werte (fehlt Datei -> 0)."""
    # TODO
    return None
