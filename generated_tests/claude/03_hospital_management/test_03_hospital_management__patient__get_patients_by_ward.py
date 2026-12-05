import pytest
from patient import get_patients_by_ward


def _patients():
    return {
        "P1": {"name": "Alice", "ward": "ICU"},
        "P2": {"name": "Bob", "ward": None},
        "P3": {"name": "Cara", "ward": "ICU"},
        "P4": {"name": "Dan", "ward": "General"},
        "P5": {"name": "Eve"},
    }


def test_matches_ward():
    assert set(get_patients_by_ward(_patients(), "ICU")) == {"P1", "P3"}


def test_single_match():
    assert list(get_patients_by_ward(_patients(), "General")) == ["P4"]


def test_no_match():
    assert get_patients_by_ward(_patients(), "Maternity") == {}


def test_empty_patients():
    assert get_patients_by_ward({}, "ICU") == {}


def test_none_ward_matches_none_and_missing():
    assert set(get_patients_by_ward(_patients(), None)) == {"P2", "P5"}


def test_missing_ward_key_does_not_raise():
    assert get_patients_by_ward({"P1": {"name": "X"}}, "ICU") == {}


def test_case_sensitive():
    assert get_patients_by_ward(_patients(), "icu") == {}


def test_returns_same_info_objects():
    patients = _patients()
    result = get_patients_by_ward(patients, "ICU")
    assert result["P1"] is patients["P1"]


def test_does_not_mutate_input():
    patients = _patients()
    before = {k: dict(v) for k, v in patients.items()}
    get_patients_by_ward(patients, "ICU")
    assert patients == before


def test_none_patients_raises():
    with pytest.raises(AttributeError):
        get_patients_by_ward(None, "ICU")


def test_non_dict_info_raises():
    with pytest.raises(AttributeError):
        get_patients_by_ward({"P1": "ICU"}, "ICU")
