import pytest
from ward import add_ward


def test_add_ward_success():
    wards = {}
    assert add_ward(wards, "W1", "General A", "General", 10) == (True, "Ward added")
    assert wards["W1"] == {
        "name": "General A", "type": "General",
        "total_beds": 10, "occupied_beds": 0,
        "patients": [], "active": True,
    }


def test_add_multiple_wards():
    wards = {}
    add_ward(wards, "W1", "A", "ICU", 5)
    add_ward(wards, "W2", "B", "General", 20)
    assert set(wards) == {"W1", "W2"}


def test_patients_lists_independent():
    wards = {}
    add_ward(wards, "W1", "A", "ICU", 5)
    add_ward(wards, "W2", "B", "ICU", 5)
    wards["W1"]["patients"].append("P1")
    assert wards["W2"]["patients"] == []


def test_duplicate_ward_rejected():
    wards = {}
    add_ward(wards, "W1", "A", "ICU", 5)
    assert add_ward(wards, "W1", "B", "General", 10) == (False, "Ward already exists")
    assert wards["W1"]["name"] == "A"


def test_duplicate_checked_before_beds():
    wards = {"W1": {}}
    assert add_ward(wards, "W1", "A", "ICU", 0) == (False, "Ward already exists")


def test_one_bed_is_valid():
    wards = {}
    assert add_ward(wards, "W1", "A", "ICU", 1)[0] is True


@pytest.mark.parametrize("beds", [0, -1, -100])
def test_non_positive_beds_rejected(beds):
    wards = {}
    assert add_ward(wards, "W1", "A", "ICU", beds) == (False, "Total beds must be positive")
    assert wards == {}


def test_float_beds_accepted():
    wards = {}
    assert add_ward(wards, "W1", "A", "ICU", 2.5)[0] is True
    assert wards["W1"]["total_beds"] == 2.5


def test_large_bed_count():
    wards = {}
    add_ward(wards, "W1", "A", "ICU", 10**6)
    assert wards["W1"]["total_beds"] == 10**6


def test_beds_none_raises():
    with pytest.raises(TypeError):
        add_ward({}, "W1", "A", "ICU", None)


def test_beds_string_raises():
    with pytest.raises(TypeError):
        add_ward({}, "W1", "A", "ICU", "10")


def test_none_wards_raises():
    with pytest.raises(TypeError):
        add_ward(None, "W1", "A", "ICU", 10)
