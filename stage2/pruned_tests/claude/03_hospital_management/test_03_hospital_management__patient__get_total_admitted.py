import pytest
from patient import get_total_admitted


def test_counts_admitted():
    patients = {
        "P1": {"admitted": True},
        "P2": {"admitted": False},
        "P3": {"admitted": True},
    }
    assert get_total_admitted(patients) == 2


def test_empty_returns_zero():
    assert get_total_admitted({}) == 0


def test_none_admitted():
    assert get_total_admitted({"P1": {"admitted": False}, "P2": {"admitted": False}}) == 0


def test_all_admitted():
    patients = {f"P{i}": {"admitted": True} for i in range(10)}
    assert get_total_admitted(patients) == 10


def test_truthy_values():
    patients = {"P1": {"admitted": 1}, "P2": {"admitted": "x"}, "P3": {"admitted": 0}, "P4": {"admitted": None}}
    assert get_total_admitted(patients) == 2


def test_returns_int():
    assert isinstance(get_total_admitted({"P1": {"admitted": True}}), int)


def test_does_not_mutate():
    patients = {"P1": {"admitted": True}}
    get_total_admitted(patients)
    assert patients == {"P1": {"admitted": True}}


def test_missing_admitted_key_raises():
    with pytest.raises(KeyError):
        get_total_admitted({"P1": {"name": "X"}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_total_admitted(None)


def test_list_input_raises():
    with pytest.raises(AttributeError):
        get_total_admitted([{"admitted": True}])
