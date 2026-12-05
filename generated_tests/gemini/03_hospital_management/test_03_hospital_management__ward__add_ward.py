import pytest
from ward import add_ward


def test_add_ward_success():
    wards = {}
    ok, msg = add_ward(wards, "W1", "General", "general", 10)
    assert ok is True
    assert msg == "Ward added"
    assert wards["W1"] == {
        "name": "General",
        "type": "general",
        "total_beds": 10,
        "occupied_beds": 0,
        "patients": [],
        "active": True,
    }


def test_add_ward_minimum_positive_beds():
    wards = {}
    ok, msg = add_ward(wards, "W1", "ICU", "icu", 1)
    assert ok is True
    assert msg == "Ward added"
    assert wards["W1"]["total_beds"] == 1


def test_add_ward_duplicate():
    wards = {
        "W1": {
            "name": "General",
            "type": "general",
            "total_beds": 10,
            "occupied_beds": 2,
            "patients": ["P1", "P2"],
            "active": True,
        }
    }
    ok, msg = add_ward(wards, "W1", "Other", "icu", 5)
    assert ok is False
    assert msg == "Ward already exists"
    assert wards["W1"]["name"] == "General"


def test_add_ward_non_positive_beds():
    wards = {}
    ok_zero, msg_zero = add_ward(wards, "W1", "General", "general", 0)
    assert ok_zero is False
    assert msg_zero == "Total beds must be positive"
    assert "W1" not in wards

    ok_neg, msg_neg = add_ward(wards, "W2", "ICU", "icu", -3)
    assert ok_neg is False
    assert msg_neg == "Total beds must be positive"
    assert "W2" not in wards


def test_add_ward_invalid_inputs():
    with pytest.raises(TypeError):
        add_ward(None, "W1", "General", "general", 5)
    with pytest.raises(TypeError):
        add_ward({}, "W1", "General", "general", None)
    with pytest.raises(TypeError):
        add_ward({}, "W1", "General", "general", "10")
