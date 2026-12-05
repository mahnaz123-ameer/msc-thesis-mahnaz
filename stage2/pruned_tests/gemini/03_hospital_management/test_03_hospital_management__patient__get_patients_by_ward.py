import pytest
from patient import get_patients_by_ward


def test_get_patients_by_ward_matches():
    patients = {
        "P001": {"name": "Alice", "ward": "Cardiology"},
        "P002": {"name": "Bob", "ward": "ICU"},
        "P003": {"name": "Charlie", "ward": "Cardiology"},
    }
    result = get_patients_by_ward(patients, "Cardiology")
    assert result == {
        "P001": {"name": "Alice", "ward": "Cardiology"},
        "P003": {"name": "Charlie", "ward": "Cardiology"},
    }


def test_get_patients_by_ward_no_match():
    patients = {"P001": {"name": "Alice", "ward": "ICU"}}
    assert get_patients_by_ward(patients, "Pediatrics") == {}


def test_get_patients_by_ward_empty_patients():
    assert get_patients_by_ward({}, "ICU") == {}


def test_get_patients_by_ward_missing_ward_key():
    patients = {
        "P001": {"name": "Alice"},
        "P002": {"name": "Bob", "ward": "ICU"},
    }
    assert get_patients_by_ward(patients, "ICU") == {
        "P002": {"name": "Bob", "ward": "ICU"}
    }


def test_get_patients_by_ward_none_ward():
    patients = {
        "P001": {"name": "Alice", "ward": None},
        "P002": {"name": "Bob"},
        "P003": {"name": "Charlie", "ward": "ICU"},
    }
    assert get_patients_by_ward(patients, None) == {
        "P001": {"name": "Alice", "ward": None},
        "P002": {"name": "Bob"},
    }


def test_get_patients_by_ward_invalid_patients_type():
    with pytest.raises(AttributeError):
        get_patients_by_ward(None, "ICU")


def test_get_patients_by_ward_invalid_record_type():
    with pytest.raises(AttributeError):
        get_patients_by_ward({"P001": None}, "ICU")
