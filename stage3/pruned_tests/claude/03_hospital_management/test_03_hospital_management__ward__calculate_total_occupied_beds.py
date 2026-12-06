import pytest
from ward import calculate_total_occupied_beds


def test_total_occupied_multiple_wards():
    wards = {
        "W1": {"total_beds": 20, "occupied_beds": 12},
        "W2": {"total_beds": 10, "occupied_beds": 7},
        "W3": {"total_beds": 15, "occupied_beds": 1},
    }
    assert calculate_total_occupied_beds(wards) == 20


def test_total_occupied_single_ward():
    assert calculate_total_occupied_beds({"W1": {"total_beds": 5, "occupied_beds": 3}}) == 3


def test_total_occupied_empty_wards():
    assert calculate_total_occupied_beds({}) == 0


def test_total_occupied_all_zero():
    wards = {
        "W1": {"total_beds": 5, "occupied_beds": 0},
        "W2": {"total_beds": 5, "occupied_beds": 0},
    }
    assert calculate_total_occupied_beds(wards) == 0


def test_total_occupied_ignores_total_beds():
    wards = {"W1": {"total_beds": 1000, "occupied_beds": 4}}
    assert calculate_total_occupied_beds(wards) == 4


def test_total_occupied_large_values():
    wards = {f"W{i}": {"total_beds": 100, "occupied_beds": 100} for i in range(100)}
    assert calculate_total_occupied_beds(wards) == 10000


def test_total_occupied_returns_int():
    assert isinstance(calculate_total_occupied_beds({"W1": {"occupied_beds": 2}}), int)


def test_total_occupied_does_not_modify_input():
    wards = {"W1": {"total_beds": 5, "occupied_beds": 2}}
    calculate_total_occupied_beds(wards)
    assert wards == {"W1": {"total_beds": 5, "occupied_beds": 2}}


def test_total_occupied_missing_key_raises_key_error():
    with pytest.raises(KeyError):
        calculate_total_occupied_beds({"W1": {"total_beds": 5}})


def test_total_occupied_non_numeric_raises_type_error():
    with pytest.raises(TypeError):
        calculate_total_occupied_beds({"W1": {"occupied_beds": "5"}})


def test_total_occupied_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_total_occupied_beds(None)
