import pytest
from ward import calculate_total_occupied_beds


def test_normal_case():
    wards = {
        "ICU": {"occupied_beds": 5},
        "Emergency": {"occupied_beds": 12},
        "Pediatrics": {"occupied_beds": 8},
    }
    assert calculate_total_occupied_beds(wards) == 25


def test_empty_wards():
    wards = {}
    assert calculate_total_occupied_beds(wards) == 0


def test_zero_occupied_beds():
    wards = {
        "ICU": {"occupied_beds": 0},
        "Emergency": {"occupied_beds": 0},
    }
    assert calculate_total_occupied_beds(wards) == 0


def test_negative_occupied_beds():
    # Though logically invalid in a real hospital, the function should sum whatever values are present
    wards = {
        "ICU": {"occupied_beds": -2},
        "Emergency": {"occupied_beds": 10},
    }
    assert calculate_total_occupied_beds(wards) == 8


def test_invalid_input_missing_key():
    wards = {
        "ICU": {"capacity": 10},  # Missing "occupied_beds" key
    }
    with pytest.raises(KeyError):
        calculate_total_occupied_beds(wards)


def test_invalid_input_not_a_dict():
    wards = ["not", "a", "dict"]
    with pytest.raises((AttributeError, TypeError)):
        calculate_total_occupied_beds(wards)
