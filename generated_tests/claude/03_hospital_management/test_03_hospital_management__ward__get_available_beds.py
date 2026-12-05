import pytest
from ward import get_available_beds


@pytest.fixture
def wards():
    return {
        "W1": {"name": "General", "total_beds": 20, "occupied_beds": 12},
        "W2": {"name": "ICU", "total_beds": 10, "occupied_beds": 10},
        "W3": {"name": "Maternity", "total_beds": 8, "occupied_beds": 0},
    }


def test_available_beds_partially_occupied(wards):
    assert get_available_beds(wards, "W1") == 8


def test_available_beds_full_ward(wards):
    assert get_available_beds(wards, "W2") == 0


def test_available_beds_empty_ward(wards):
    assert get_available_beds(wards, "W3") == 8


def test_available_beds_over_capacity_is_negative():
    wards = {"W1": {"total_beds": 5, "occupied_beds": 7}}
    assert get_available_beds(wards, "W1") == -2


def test_available_beds_zero_capacity():
    wards = {"W1": {"total_beds": 0, "occupied_beds": 0}}
    assert get_available_beds(wards, "W1") == 0


def test_available_beds_unknown_ward_returns_zero(wards):
    assert get_available_beds(wards, "W99") == 0


def test_available_beds_empty_wards():
    assert get_available_beds({}, "W1") == 0


def test_available_beds_none_id(wards):
    assert get_available_beds(wards, None) == 0


def test_available_beds_case_sensitive(wards):
    assert get_available_beds(wards, "w1") == 0


def test_available_beds_does_not_modify(wards):
    before = {k: dict(v) for k, v in wards.items()}
    get_available_beds(wards, "W1")
    assert wards == before


def test_available_beds_missing_key_raises_key_error():
    with pytest.raises(KeyError):
        get_available_beds({"W1": {"total_beds": 5}}, "W1")


def test_available_beds_non_numeric_raises_type_error():
    with pytest.raises(TypeError):
        get_available_beds({"W1": {"total_beds": "5", "occupied_beds": 2}}, "W1")


def test_available_beds_unhashable_id_raises_type_error(wards):
    with pytest.raises(TypeError):
        get_available_beds(wards, ["W1"])
