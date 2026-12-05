import pytest
from ward import is_ward_full


@pytest.fixture
def wards():
    return {
        "W1": {"name": "General", "total_beds": 20, "occupied_beds": 12},
        "W2": {"name": "ICU", "total_beds": 10, "occupied_beds": 10},
        "W3": {"name": "Overflow", "total_beds": 5, "occupied_beds": 6},
        "W4": {"name": "Closed", "total_beds": 0, "occupied_beds": 0},
    }


def test_partially_occupied_ward_not_full(wards):
    assert is_ward_full(wards, "W1") is False


def test_exactly_full_ward(wards):
    assert is_ward_full(wards, "W2") is True


def test_over_capacity_ward_is_full(wards):
    assert is_ward_full(wards, "W3") is True


def test_zero_capacity_ward_is_full(wards):
    assert is_ward_full(wards, "W4") is True


def test_one_bed_free_not_full():
    wards = {"W1": {"total_beds": 10, "occupied_beds": 9}}
    assert is_ward_full(wards, "W1") is False


def test_empty_ward_not_full():
    wards = {"W1": {"total_beds": 10, "occupied_beds": 0}}
    assert is_ward_full(wards, "W1") is False


def test_unknown_ward_returns_false(wards):
    assert is_ward_full(wards, "W99") is False


def test_empty_wards_returns_false():
    assert is_ward_full({}, "W1") is False


def test_none_ward_id_returns_false(wards):
    assert is_ward_full(wards, None) is False


def test_does_not_modify_wards(wards):
    before = {k: dict(v) for k, v in wards.items()}
    is_ward_full(wards, "W2")
    assert wards == before


def test_missing_key_raises_key_error():
    with pytest.raises(KeyError):
        is_ward_full({"W1": {"total_beds": 5}}, "W1")


def test_incomparable_types_raise_type_error():
    with pytest.raises(TypeError):
        is_ward_full({"W1": {"total_beds": "5", "occupied_beds": 2}}, "W1")
