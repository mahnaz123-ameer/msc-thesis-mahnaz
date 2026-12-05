import pytest
from ward import get_patients_in_ward


@pytest.fixture
def wards():
    return {
        "W1": {"name": "General", "total_beds": 10, "occupied_beds": 2, "patients": ["P1", "P2"]},
        "W2": {"name": "ICU", "total_beds": 5, "occupied_beds": 0, "patients": []},
    }


def test_get_patients_in_ward_with_patients(wards):
    assert get_patients_in_ward(wards, "W1") == ["P1", "P2"]


def test_get_patients_in_empty_ward(wards):
    assert get_patients_in_ward(wards, "W2") == []


def test_returns_same_list_object(wards):
    assert get_patients_in_ward(wards, "W1") is wards["W1"]["patients"]


def test_order_is_preserved():
    wards = {"W1": {"patients": ["P3", "P1", "P2"]}}
    assert get_patients_in_ward(wards, "W1") == ["P3", "P1", "P2"]


def test_unknown_ward_returns_empty_list(wards):
    assert get_patients_in_ward(wards, "W99") == []


def test_empty_wards_returns_empty_list():
    assert get_patients_in_ward({}, "W1") == []


def test_unknown_ward_returns_new_list_each_time(wards):
    first = get_patients_in_ward(wards, "W99")
    first.append("P9")
    assert get_patients_in_ward(wards, "W99") == []


def test_none_ward_id_returns_empty_list(wards):
    assert get_patients_in_ward(wards, None) == []


def test_case_sensitive_ward_id(wards):
    assert get_patients_in_ward(wards, "w1") == []


def test_missing_patients_key_raises_key_error():
    with pytest.raises(KeyError):
        get_patients_in_ward({"W1": {"name": "General"}}, "W1")


def test_unhashable_ward_id_raises_type_error(wards):
    with pytest.raises(TypeError):
        get_patients_in_ward(wards, ["W1"])
