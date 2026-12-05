import pytest
from patient import search_by_name


def _sample_patients():
    return {
        "P001": {"name": "Alice Johnson", "age": 30},
        "P002": {"name": "Bob Smith", "age": 45},
        "P003": {"name": "alicia Keys", "age": 28},
    }


def test_search_exact_name():
    patients = _sample_patients()
    result = search_by_name(patients, "Bob Smith")
    assert result == {"P002": {"name": "Bob Smith", "age": 45}}


def test_search_partial_and_case_insensitive():
    patients = _sample_patients()
    result = search_by_name(patients, "ALI")
    assert set(result.keys()) == {"P001", "P003"}


def test_search_no_match():
    patients = _sample_patients()
    assert search_by_name(patients, "Charlie") == {}


def test_search_empty_patients():
    assert search_by_name({}, "Alice") == {}


def test_search_empty_query_returns_all():
    patients = _sample_patients()
    assert search_by_name(patients, "") == patients


def test_search_invalid_name_type():
    patients = _sample_patients()
    with pytest.raises(AttributeError):
        search_by_name(patients, None)
    with pytest.raises(AttributeError):
        search_by_name(patients, 123)


def test_search_invalid_patients_structure():
    with pytest.raises(AttributeError):
        search_by_name(None, "Alice")
    with pytest.raises(KeyError):
        search_by_name({"P1": {"age": 20}}, "Alice")
