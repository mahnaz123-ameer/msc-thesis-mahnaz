import pytest
from ward import calculate_total_hospital_capacity


def test_calculate_capacity_all_active():
    wards = {
        "W1": {"total_beds": 10, "active": True},
        "W2": {"total_beds": 5, "active": True},
    }
    assert calculate_total_hospital_capacity(wards) == 15


def test_calculate_capacity_mixed_active_and_inactive():
    wards = {
        "W1": {"total_beds": 10, "active": True},
        "W2": {"total_beds": 20, "active": False},
        "W3": {"total_beds": 8, "active": True},
    }
    assert calculate_total_hospital_capacity(wards) == 18


def test_calculate_capacity_all_inactive():
    wards = {
        "W1": {"total_beds": 10, "active": False},
        "W2": {"total_beds": 5, "active": False},
    }
    assert calculate_total_hospital_capacity(wards) == 0


def test_calculate_capacity_empty():
    assert calculate_total_hospital_capacity({}) == 0


def test_calculate_capacity_zero_beds_ward():
    wards = {"W1": {"total_beds": 0, "active": True}}
    assert calculate_total_hospital_capacity(wards) == 0


def test_calculate_capacity_invalid_inputs():
    with pytest.raises(AttributeError):
        calculate_total_hospital_capacity(None)
    with pytest.raises(KeyError):
        calculate_total_hospital_capacity({"W1": {"total_beds": 5}})
    with pytest.raises(TypeError):
        calculate_total_hospital_capacity({"W1": {"total_beds": "five", "active": True}})
