import ast
from pathlib import Path

from wichtel.budget import gesamt_kosten, kosten_pro_person, ueber_budget
from wichtel.models import Geschenk, Kind, Person

GESCHENKE = [
    Geschenk("Buch", 12.5, "Anna"),
    Geschenk("Tee", 7.5, "Anna"),
    Geschenk("Lego", 40, "Ben"),
    Geschenk("Puppe", 16, "Carla"),
]


def test_gesamt_kosten():
    assert gesamt_kosten(GESCHENKE) == 76
    assert gesamt_kosten([]) == 0


def test_kosten_pro_person():
    assert kosten_pro_person(GESCHENKE) == {"Anna": 20.0, "Ben": 40, "Carla": 16}
    assert kosten_pro_person([]) == {}


def test_ueber_budget():
    personen = [
        Person("Anna", budget=20),        # 20.0 von 20 -> genau am Limit, OK
        Person("Ben", budget=30),         # 40 von 30 -> drüber
        Kind("Carla", 6, budget=100),     # Limit 15, Kosten 16 -> drüber
        Person("Dieter", budget=5),       # keine Geschenke -> OK
    ]
    assert ueber_budget(personen, GESCHENKE) == ["Ben", "Carla"]


def test_eigene_tests_vorhanden():
    """Prüft, ob DU mindestens 3 eigene Tests mit assert geschrieben hast."""
    pfad = Path(__file__).with_name("test_tag19_eigene.py")
    baum = ast.parse(pfad.read_text(encoding="utf-8"))
    tests = [
        knoten for knoten in ast.walk(baum)
        if isinstance(knoten, ast.FunctionDef) and knoten.name.startswith("test_")
        and any(isinstance(k, ast.Assert) for k in ast.walk(knoten))
    ]
    assert len(tests) >= 3, (
        f"In test_tag19_eigene.py gibt es erst {len(tests)} Test(s) mit assert – schreibe mindestens 3!"
    )
