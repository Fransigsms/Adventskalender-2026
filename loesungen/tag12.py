from pathlib import Path


def speichere_liste(pfad, zeilen):
    with open(pfad, "w", encoding="utf-8") as datei:
        for zeile in zeilen:
            datei.write(zeile + "\n")


def lade_liste(pfad):
    pfad = Path(pfad)
    if not pfad.exists():
        return []
    return pfad.read_text(encoding="utf-8").splitlines()


def haenge_an(pfad, zeile):
    with open(pfad, "a", encoding="utf-8") as datei:
        datei.write(zeile + "\n")


def zeilen_zaehlen(pfad):
    return len(lade_liste(pfad))
