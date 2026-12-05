import pytest
from ward import calculate_total_hospital_capacity


def test_sums_active_wards():
    wards = {
        "W1": {"total_beds": 10, "active": True},
        "W2": {"total_beds": 20, "active": True},
    }
    assert calculate_total_hospital_capacity(wards) == 30


def test_excludes_inactive():
    wards = {
        "W1": {"total_beds": 10, "active": True},
        "W2": {"total_beds": 20, "active": False},
    }
    assert calculate_total_hospital_capacity(wards) == 10


def test_all_inactive_returns_zero():
    wards = {"W1": {"total_beds": 10, "active": False}}
    assert calculate_total_hospital_capacity(wards) == 0


def test_empty_returns_zero():
    assert calculate_total_hospital_capacity({}) == 0


def test_occupied_does_not_matter():
    wards = {"W1": {"total_beds": 10, "occupied_beds": 10, "active": True}}
    assert calculate_total_hospital_capacity(wards) == 10


def test_float_beds():
    wards = {"W1": {"total_beds": 1.5, "active": True}, "W2": {"total_beds": 2.5, "active": True}}
    assert calculate_total_hospital_capacity(wards) == pytest.approx(4.0)


def test_single_ward():
    assert calculate_total_hospital_capacity({"W1": {"total_beds": 7, "active": True}}) == 7


def test_does_not_mutate():
    wards = {"W1": {"total_beds": 7, "active": True}}
    calculate_total_hospital_capacity(wards)
    assert wards == {"W1": {"total_beds": 7, "active": True}}


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        calculate_total_hospital_capacity({"W1": {"total_beds": 5}})


def test_missing_total_beds_key_raises():
    with pytest.raises(KeyError):
        calculate_total_hospital_capacity({"W1": {"active": True}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        calculate_total_hospital_capacity(None)


def test_non_numeric_beds_raises():
    with pytest.raises(TypeError):
        calculate_total_hospital_capacity({"W1": {"total_beds": "5", "active": True}})
