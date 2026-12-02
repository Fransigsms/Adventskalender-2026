#!/usr/bin/env python3
"""Hilfsprogramm für den Python-Adventskalender 2026.

Benutzung:
    python kalender.py                 zeigt Übersicht & das heutige Türchen
    python kalender.py tag 5           zeigt Titel & Ordner von Tag 5
    python kalender.py test 5          prüft deine Lösung für Tag 5
    python kalender.py status          prüft alle freigeschalteten Tage
    python kalender.py pruefe-loesungen  (für Maintainer) testet die Musterlösungen
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
START = date(2026, 12, 1)

TITEL = {
    1: "Hallo, Python!",
    2: "Rechnen mit Zahlen",
    3: "Texte (Strings)",
    4: "Entscheidungen (if/else)",
    5: "Schleifen",
    6: "Listen",
    7: "Dictionaries",
    8: "Funktionen richtig nutzen",
    9: "Tuples, Sets & zip",
    10: "Comprehensions & Sortieren",
    11: "Fehler behandeln",
    12: "Dateien lesen & schreiben",
    13: "JSON: Daten speichern",
    14: "Module & Standardbibliothek",
    15: "Wichtel-Werkstatt: Klassen I (Person)",
    16: "Klassen II (Geschenk & dataclass)",
    17: "Vererbung (Kind)",
    18: "Wichtel-Auslosung",
    19: "Tests schreiben (pytest)",
    20: "Speichern & Laden (Persistenz)",
    21: "Die Wichtelrunde (alles verbinden)",
    22: "Der Bericht",
    23: "Kommandozeile (argparse)",
    24: "Finale: Bescherung! 🎁",
}

PHASEN = {
    range(1, 15): "Phase 1 – Grundlagen",
    range(15, 25): "Phase 2 – Wichtel-Werkstatt (dein eigenes System)",
}


def heute() -> date:
    wert = os.environ.get("KALENDER_HEUTE")
    return date.fromisoformat(wert) if wert else date.today()


def freigeschaltet(tag: int, stichtag: date | None = None) -> bool:
    return (stichtag or heute()) >= START + timedelta(days=tag - 1)


def tests_fuer(tag: int) -> list[Path]:
    if tag <= 14:
        return [ROOT / "tage" / f"tag{tag:02d}" / "test_aufgabe.py"]
    dateien = [ROOT / "projekt" / "tests" / f"test_tag{tag}.py"]
    if tag == 19:
        dateien.append(ROOT / "projekt" / "tests" / "test_tag19_eigene.py")
    return dateien


def pytest_lauf(dateien: list[Path], cwd: Path, still: bool = False) -> int:
    cmd = [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", "-q" if still else "-v"]
    cmd += ["--tb=short", "--no-header"] + [str(d) for d in dateien]
    ergebnis = subprocess.run(cmd, cwd=cwd, capture_output=still, text=True)
    return ergebnis.returncode


def ordner_fuer(tag: int) -> Path:
    return ROOT / ("tage" / Path(f"tag{tag:02d}"))


def pruefe_tag(tag: int, still: bool = False) -> int:
    dateien = tests_fuer(tag)
    cwd = dateien[0].parent
    return pytest_lauf(dateien, cwd, still)


def pruefe_loesung(tag: int) -> int:
    """Kopiert die Musterlösung in ein Temp-Verzeichnis und testet sie dort."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_pfad = Path(tmp)
        if tag <= 14:
            quelle = ROOT / "loesungen" / f"tag{tag:02d}.py"
            shutil.copy(quelle, tmp_pfad / "aufgabe.py")
            shutil.copy(tests_fuer(tag)[0], tmp_pfad / "test_aufgabe.py")
            return pytest_lauf([tmp_pfad / "test_aufgabe.py"], tmp_pfad, still=True)
        projekt = tmp_pfad / "projekt"
        shutil.copytree(ROOT / "projekt", projekt, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(ROOT / "loesungen" / "projekt", projekt, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__"))
        dateien = [projekt / "tests" / p.name for p in tests_fuer(tag)]
        return pytest_lauf(dateien, projekt, still=True)


def zeige_uebersicht() -> None:
    stichtag = heute()
    print("🎄  Python-Adventskalender 2026  🎄")
    print(f"Heute ist der {stichtag.strftime('%d.%m.%Y')}.\n")
    aktuell = None
    if START <= stichtag <= date(2026, 12, 24):
        aktuell = (stichtag - START).days + 1
    elif stichtag > date(2026, 12, 24):
        aktuell = 24
    for bereich, name in PHASEN.items():
        print(f"{name}")
        for tag in bereich:
            symbol = "🔓" if freigeschaltet(tag, stichtag) else "🔒"
            marke = "  ◀ heute" if tag == aktuell else ""
            print(f"  {symbol} Tag {tag:2d}: {TITEL[tag]}{marke}")
        print()
    if aktuell is None:
        print("Der Kalender startet am 1. Dezember 2026 – bis bald!")
    else:
        print(f"Dein heutiges Türchen: Tag {aktuell} → tage/tag{aktuell:02d}/README.md")
        print(f"Danach prüfen mit:     python kalender.py test {aktuell}")


def zeige_tag(tag: int) -> None:
    readme = ordner_fuer(tag) / "README.md"
    print(f"Tag {tag}: {TITEL[tag]}")
    print(f"Anleitung: {readme.relative_to(ROOT)}")
    if tag <= 14:
        print(f"Aufgabe:   {(ordner_fuer(tag) / 'aufgabe.py').relative_to(ROOT)}")
    else:
        print("Aufgabe:   siehe Anleitung (Dateien in projekt/wichtel/)")
    print(f"Prüfen:    python kalender.py test {tag}")


def hole_tag(args: list[str]) -> int:
    if len(args) < 2 or not args[1].isdigit() or not 1 <= int(args[1]) <= 24:
        sys.exit("Bitte eine Tagesnummer von 1 bis 24 angeben, z. B.: python kalender.py test 5")
    return int(args[1])


def main(args: list[str]) -> int:
    befehl = args[0] if args else "heute"
    if befehl in ("heute", "uebersicht"):
        zeige_uebersicht()
        return 0
    if befehl == "tag":
        zeige_tag(hole_tag(args))
        return 0
    if befehl == "test":
        tag = hole_tag(args)
        if not freigeschaltet(tag):
            print(f"🔒 Tag {tag} ist noch nicht freigeschaltet – komm am "
                  f"{(START + timedelta(days=tag - 1)).strftime('%d.%m.')} wieder!")
            return 0
        return pruefe_tag(tag)
    if befehl == "status":
        print("Fortschritt (✅ bestanden · ❌ noch offen · 🔒 gesperrt)\n")
        geschafft = 0
        for tag in range(1, 25):
            if not freigeschaltet(tag):
                print(f"  🔒 Tag {tag:2d}: {TITEL[tag]}")
                continue
            ok = pruefe_tag(tag, still=True) == 0
            geschafft += ok
            print(f"  {'✅' if ok else '❌'} Tag {tag:2d}: {TITEL[tag]}")
        print(f"\n{geschafft} von 24 Türchen geschafft.")
        return 0
    if befehl == "pruefe-loesungen":
        fehler = []
        for tag in range(1, 25):
            ok = pruefe_loesung(tag) == 0
            print(f"  {'✅' if ok else '❌'} Tag {tag:2d}")
            if not ok:
                fehler.append(tag)
        if fehler:
            print(f"\nMusterlösung schlägt fehl bei: {fehler}")
            return 1
        print("\nAlle Musterlösungen bestehen ihre Tests.")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
