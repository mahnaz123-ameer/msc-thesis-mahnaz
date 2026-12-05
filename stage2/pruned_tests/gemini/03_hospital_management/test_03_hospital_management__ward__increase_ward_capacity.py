import pytest
from ward import increase_ward_capacity


def test_increase_ward_capacity_success():
    wards = {"W1": {"total_beds": 10, "occupied_beds": 4}}
    ok, msg = increase_ward_capacity(wards, "W1", 5)
    assert ok is True
    assert msg == "5 beds added"
    assert wards["W1"]["total_beds"] == 15


def test_increase_ward_capacity_single_bed():
    wards = {"W1": {"total_beds": 0}}
    ok, msg = increase_ward_capacity(wards, "W1", 1)
    assert ok is True
    assert msg == "1 beds added"
    assert wards["W1"]["total_beds"] == 1


def test_increase_ward_capacity_multiple_calls():
    wards = {"W1": {"total_beds": 10}}
    ok1, _ = increase_ward_capacity(wards, "W1", 3)
    ok2, _ = increase_ward_capacity(wards, "W1", 7)
    assert ok1 is True and ok2 is True
    assert wards["W1"]["total_beds"] == 20


def test_increase_ward_capacity_ward_not_found():
    wards = {"W1": {"total_beds": 10}}
    ok, msg = increase_ward_capacity(wards, "W99", 5)
    assert ok is False
    assert msg == "Ward not found"
    assert wards["W1"]["total_beds"] == 10


def test_increase_ward_capacity_empty_wards():
    ok, msg = increase_ward_capacity({}, "W1", 5)
    assert ok is False
    assert msg == "Ward not found"


@pytest.mark.parametrize("bad_beds", [0, -1, -10])
def test_increase_ward_capacity_non_positive_beds(bad_beds):
    wards = {"W1": {"total_beds": 10}}
    ok, msg = increase_ward_capacity(wards, "W1", bad_beds)
    assert ok is False
    assert msg == "Must add at least 1 bed"
    assert wards["W1"]["total_beds"] == 10


def test_increase_ward_capacity_invalid_inputs():
    with pytest.raises(TypeError):
        increase_ward_capacity(None, "W1", 5)

    wards = {"W1": {"total_beds": 10}}
    with pytest.raises(TypeError):
        increase_ward_capacity(wards, "W1", None)
    with pytest.raises(TypeError):
        increase_ward_capacity(wards, "W1", "5")

    with pytest.raises(KeyError):
        increase_ward_capacity({"W1": {}}, "W1", 5)
