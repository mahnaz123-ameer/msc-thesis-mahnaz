import pytest
from patient import get_patients_by_blood_group


def _patients():
    return {
        "P1": {"name": "Alice", "blood_group": "A+"},
        "P2": {"name": "Bob", "blood_group": "O-"},
        "P3": {"name": "Cara", "blood_group": "A+"},
        "P4": {"name": "Dan", "blood_group": "AB+"},
    }


def test_matches_blood_group():
    assert set(get_patients_by_blood_group(_patients(), "A+")) == {"P1", "P3"}


def test_single_match():
    result = get_patients_by_blood_group(_patients(), "O-")
    assert list(result) == ["P2"]
    assert result["P2"]["name"] == "Bob"


def test_no_match_returns_empty():
    assert get_patients_by_blood_group(_patients(), "B-") == {}


def test_empty_patients():
    assert get_patients_by_blood_group({}, "A+") == {}


def test_case_sensitive():
    assert get_patients_by_blood_group(_patients(), "a+") == {}


def test_sign_matters():
    assert get_patients_by_blood_group(_patients(), "A-") == {}


def test_whitespace_not_stripped():
    assert get_patients_by_blood_group(_patients(), " A+") == {}


def test_none_blood_group_matches_nothing():
    assert get_patients_by_blood_group(_patients(), None) == {}


def test_does_not_mutate_input():
    patients = _patients()
    before = {k: dict(v) for k, v in patients.items()}
    get_patients_by_blood_group(patients, "A+")
    assert patients == before


def test_missing_blood_group_key_raises():
    with pytest.raises(KeyError):
        get_patients_by_blood_group({"P1": {"name": "X"}}, "A+")


def test_none_patients_raises():
    with pytest.raises(AttributeError):
        get_patients_by_blood_group(None, "A+")
