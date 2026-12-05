import pytest
from patient import get_patients_by_blood_group


def test_get_patients_by_blood_group_matches():
    patients = {
        "P001": {"name": "Alice", "blood_group": "O+"},
        "P002": {"name": "Bob", "blood_group": "A-"},
        "P003": {"name": "Charlie", "blood_group": "O+"},
    }
    result = get_patients_by_blood_group(patients, "O+")
    assert result == {
        "P001": {"name": "Alice", "blood_group": "O+"},
        "P003": {"name": "Charlie", "blood_group": "O+"},
    }


def test_get_patients_by_blood_group_no_match():
    patients = {"P001": {"name": "Alice", "blood_group": "A+"}}
    assert get_patients_by_blood_group(patients, "AB-") == {}


def test_get_patients_by_blood_group_empty_patients():
    assert get_patients_by_blood_group({}, "O+") == {}


def test_get_patients_by_blood_group_case_sensitive():
    patients = {"P001": {"name": "Alice", "blood_group": "O+"}}
    assert get_patients_by_blood_group(patients, "o+") == {}


def test_get_patients_by_blood_group_invalid_group_value():
    patients = {"P001": {"name": "Alice", "blood_group": "O+"}}
    assert get_patients_by_blood_group(patients, None) == {}


def test_get_patients_by_blood_group_invalid_patients_type():
    with pytest.raises(AttributeError):
        get_patients_by_blood_group(None, "O+")


def test_get_patients_by_blood_group_missing_key():
    with pytest.raises(KeyError):
        get_patients_by_blood_group({"P001": {"name": "Alice"}}, "O+")
