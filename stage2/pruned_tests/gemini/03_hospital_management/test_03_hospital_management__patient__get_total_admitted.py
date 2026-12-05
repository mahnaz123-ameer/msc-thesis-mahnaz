import pytest
from patient import get_total_admitted


def test_get_total_admitted_mixed():
    patients = {
        "P001": {"name": "Alice", "admitted": True},
        "P002": {"name": "Bob", "admitted": False},
        "P003": {"name": "Charlie", "admitted": True},
    }
    assert get_total_admitted(patients) == 2


def test_get_total_admitted_empty():
    assert get_total_admitted({}) == 0


def test_get_total_admitted_none():
    patients = {
        "P001": {"name": "Alice", "admitted": False},
        "P002": {"name": "Bob", "admitted": False},
    }
    assert get_total_admitted(patients) == 0


def test_get_total_admitted_all():
    patients = {
        "P001": {"name": "Alice", "admitted": True},
        "P002": {"name": "Bob", "admitted": True},
    }
    assert get_total_admitted(patients) == 2


def test_get_total_admitted_invalid_input():
    with pytest.raises(AttributeError):
        get_total_admitted(None)


def test_get_total_admitted_missing_key():
    with pytest.raises(KeyError):
        get_total_admitted({"P001": {"name": "Alice"}})
