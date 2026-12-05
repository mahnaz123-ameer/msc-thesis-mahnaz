import pytest
from patient import get_admitted_patients


def _patients():
    return {
        "P1": {"name": "Alice", "admitted": True, "ward": "W1"},
        "P2": {"name": "Bob", "admitted": False, "ward": None},
        "P3": {"name": "Cara", "admitted": True, "ward": "W2"},
    }


def test_returns_only_admitted():
    result = get_admitted_patients(_patients())
    assert set(result) == {"P1", "P3"}


def test_values_are_same_objects():
    patients = _patients()
    result = get_admitted_patients(patients)
    assert result["P1"] is patients["P1"]


def test_empty_dict_returns_empty():
    assert get_admitted_patients({}) == {}


def test_none_admitted_returns_empty():
    patients = {"P1": {"admitted": False}, "P2": {"admitted": False}}
    assert get_admitted_patients(patients) == {}


def test_all_admitted_returns_all():
    patients = {"P1": {"admitted": True}, "P2": {"admitted": True}}
    assert get_admitted_patients(patients) == patients


def test_does_not_mutate_input():
    patients = _patients()
    before = {k: dict(v) for k, v in patients.items()}
    get_admitted_patients(patients)
    assert patients == before


def test_returns_new_dict():
    patients = {"P1": {"admitted": True}}
    result = get_admitted_patients(patients)
    assert result == patients
    assert result is not patients


def test_truthy_values_count_as_admitted():
    patients = {"P1": {"admitted": 1}, "P2": {"admitted": 0}, "P3": {"admitted": "yes"}, "P4": {"admitted": ""}}
    assert set(get_admitted_patients(patients)) == {"P1", "P3"}


def test_none_admitted_value_is_falsy():
    patients = {"P1": {"admitted": None}}
    assert get_admitted_patients(patients) == {}


def test_missing_admitted_key_raises():
    with pytest.raises(KeyError):
        get_admitted_patients({"P1": {"name": "X"}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_admitted_patients(None)


def test_list_input_raises():
    with pytest.raises(AttributeError):
        get_admitted_patients([{"admitted": True}])
