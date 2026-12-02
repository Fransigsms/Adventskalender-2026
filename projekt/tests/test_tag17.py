from wichtel.models import Kind, Person


def test_kind_erbt_von_person():
    k = Kind("Carla", 8)
    assert isinstance(k, Person)
    assert (k.name, k.alter, k.budget, k.wuensche) == ("Carla", 8, 10.0, [])


def test_kind_nutzt_geerbte_methoden():
    k = Kind("Carla", 8)
    assert k.wunsch_hinzufuegen("Puppe") is True
    assert k.wuensche == ["Puppe"]


def test_budget_limit():
    assert Person("Anna", budget=100).budget_limit() == 100
    assert Kind("Carla", 8, budget=100).budget_limit() == 15.0
    assert Kind("Carla", 8, budget=12).budget_limit() == 12


def test_kind_str():
    assert str(Kind("Carla", 8)) == "Carla (Kind, 8 Jahre)"


def test_kind_dict_roundtrip():
    k = Kind("Carla", 8, budget=12)
    k.wunsch_hinzufuegen("Puppe")
    daten = k.als_dict()
    assert daten == {
        "typ": "kind", "name": "Carla", "budget": 12, "wuensche": ["Puppe"], "alter": 8,
    }
    neu = Kind.aus_dict(daten)
    assert isinstance(neu, Kind)
    assert (neu.name, neu.alter, neu.budget, neu.wuensche) == ("Carla", 8, 12, ["Puppe"])
