import os
import subprocess
import sys
from pathlib import Path

import pytest

from wichtel.cli import main

PROJEKT = Path(__file__).resolve().parent.parent


@pytest.fixture
def datei(tmp_path):
    return str(tmp_path / "w.json")


def lauf(datei, *args):
    return main(["--datei", datei, *args])


def test_wunsch(datei, capsys):
    lauf(datei, "person", "Ben")
    capsys.readouterr()
    assert lauf(datei, "wunsch", "Ben", "Buch") == 0
    assert "Wunsch 'Buch' für Ben notiert." in capsys.readouterr().out
    assert lauf(datei, "wunsch", "Ben", "Buch") == 0  # doppelt: kein Absturz
    assert "steht schon" in capsys.readouterr().out


def test_wunsch_unbekannte_person(datei, capsys):
    assert lauf(datei, "wunsch", "Zoe", "Buch") == 1
    assert "Fehler:" in capsys.readouterr().err


def test_bescherung_ohne_auslosung(datei, capsys):
    lauf(datei, "person", "Anna")
    assert lauf(datei, "bescherung") == 1
    assert "Fehler:" in capsys.readouterr().err


def test_bescherung(datei, capsys):
    lauf(datei, "person", "Anna")
    lauf(datei, "person", "Ben")
    lauf(datei, "wunsch", "Ben", "Buch")
    lauf(datei, "wunsch", "Ben", "Lego")
    lauf(datei, "auslosen")        # bei 2 Personen ist das Ergebnis eindeutig
    capsys.readouterr()
    assert lauf(datei, "bescherung") == 0
    zeilen = capsys.readouterr().out.strip().split("\n")
    assert zeilen == [
        "🎄 Die Bescherung beginnt!",
        "🎁 Anna beschenkt Ben – Wünsche: Buch, Lego",
        "🎁 Ben beschenkt Anna",
        "Frohe Weihnachten! 🎅",
    ]


def test_python_m_wichtel(tmp_path):
    datei = tmp_path / "w.json"
    ergebnis = subprocess.run(
        [sys.executable, "-m", "wichtel", "--datei", str(datei), "person", "Anna"],
        cwd=PROJEKT, capture_output=True, text=True, encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )
    assert ergebnis.returncode == 0, ergebnis.stderr
    assert "Person Anna hinzugefügt." in ergebnis.stdout
    assert datei.exists()
