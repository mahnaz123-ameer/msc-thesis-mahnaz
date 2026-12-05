import pytest
from patient import get_admitted_patients


def test_get_admitted_patients_mixed():
    patients = {
        "P001": {"name": "Alice", "admitted": True, "ward": "ICU"},
        "P002": {"name": "Bob", "admitted": False, "ward": None},
        "P003": {"name": "Charlie", "admitted": True, "ward": "General"},
    }
    result = get_admitted_patients(patients)
    assert result == {
        "P001": {"name": "Alice", "admitted": True, "ward": "ICU"},
        "P003": {"name": "Charlie", "admitted": True, "ward": "General"},
    }


def test_get_admitted_patients_empty():
    assert get_admitted_patients({}) == {}


def test_get_admitted_patients_none_admitted():
    patients = {
        "P001": {"name": "Alice", "admitted": False},
        "P002": {"name": "Bob", "admitted": False},
    }
    assert get_admitted_patients(patients) == {}


def test_get_admitted_patients_all_admitted():
    patients = {
        "P001": {"name": "Alice", "admitted": True},
        "P002": {"name": "Bob", "admitted": True},
    }
    assert get_admitted_patients(patients) == patients


def test_get_admitted_patients_invalid_input():
    with pytest.raises(AttributeError):
        get_admitted_patients(None)


def test_get_admitted_patients_missing_key():
    with pytest.raises(KeyError):
        get_admitted_patients({"P001": {"name": "Alice"}})
