import pytest
from ward import increase_ward_capacity


def _wards():
    return {"W1": {"total_beds": 10, "occupied_beds": 3}}


def test_increase_success():
    wards = _wards()
    assert increase_ward_capacity(wards, "W1", 5) == (True, "5 beds added")
    assert wards["W1"]["total_beds"] == 15


def test_increase_by_one():
    wards = _wards()
    assert increase_ward_capacity(wards, "W1", 1) == (True, "1 beds added")
    assert wards["W1"]["total_beds"] == 11


def test_cumulative():
    wards = _wards()
    increase_ward_capacity(wards, "W1", 2)
    increase_ward_capacity(wards, "W1", 3)
    assert wards["W1"]["total_beds"] == 15


def test_ward_not_found():
    wards = _wards()
    assert increase_ward_capacity(wards, "W2", 5) == (False, "Ward not found")


def test_not_found_checked_first():
    assert increase_ward_capacity({}, "W1", -5) == (False, "Ward not found")


@pytest.mark.parametrize("n", [0, -1, -10])
def test_non_positive_rejected(n):
    wards = _wards()
    assert increase_ward_capacity(wards, "W1", n) == (False, "Must add at least 1 bed")
    assert wards["W1"]["total_beds"] == 10


def test_occupied_unchanged():
    wards = _wards()
    increase_ward_capacity(wards, "W1", 5)
    assert wards["W1"]["occupied_beds"] == 3


def test_float_beds():
    wards = _wards()
    assert increase_ward_capacity(wards, "W1", 0.5) == (True, "0.5 beds added")
    assert wards["W1"]["total_beds"] == 10.5


def test_none_beds_raises():
    with pytest.raises(TypeError):
        increase_ward_capacity(_wards(), "W1", None)


def test_string_beds_raises():
    with pytest.raises(TypeError):
        increase_ward_capacity(_wards(), "W1", "5")


def test_none_wards_raises():
    with pytest.raises(TypeError):
        increase_ward_capacity(None, "W1", 5)
