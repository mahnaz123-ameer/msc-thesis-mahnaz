import pytest
from ward import calculate_hospital_occupancy_rate


@pytest.fixture
def wards():
    return {
        "W1": {"name": "General", "total_beds": 20, "occupied_beds": 10, "patients": []},
        "W2": {"name": "ICU", "total_beds": 10, "occupied_beds": 5, "patients": []},
        "W3": {"name": "Maternity", "total_beds": 10, "occupied_beds": 5, "patients": []},
    }


def test_occupancy_rate_normal(wards):
    # 20 occupied out of 40 -> 50%
    assert calculate_hospital_occupancy_rate(wards) == 50.0


def test_occupancy_rate_single_ward():
    wards = {"W1": {"total_beds": 8, "occupied_beds": 2, "patients": []}}
    assert calculate_hospital_occupancy_rate(wards) == 25.0


def test_occupancy_rate_full():
    wards = {
        "W1": {"total_beds": 5, "occupied_beds": 5, "patients": []},
        "W2": {"total_beds": 3, "occupied_beds": 3, "patients": []},
    }
    assert calculate_hospital_occupancy_rate(wards) == 100.0


def test_occupancy_rate_all_empty():
    wards = {"W1": {"total_beds": 5, "occupied_beds": 0, "patients": []}}
    assert calculate_hospital_occupancy_rate(wards) == 0.0


def test_occupancy_rate_rounded_to_two_decimals():
    wards = {"W1": {"total_beds": 3, "occupied_beds": 1, "patients": []}}
    assert calculate_hospital_occupancy_rate(wards) == 33.33


def test_occupancy_rate_rounding_up():
    wards = {"W1": {"total_beds": 3, "occupied_beds": 2, "patients": []}}
    assert calculate_hospital_occupancy_rate(wards) == 66.67


def test_occupancy_rate_empty_wards_returns_zero():
    assert calculate_hospital_occupancy_rate({}) == 0.0


def test_occupancy_rate_zero_capacity_returns_zero():
    wards = {"W1": {"total_beds": 0, "occupied_beds": 0, "patients": []}}
    assert calculate_hospital_occupancy_rate(wards) == 0.0


def test_occupancy_rate_returns_float(wards):
    assert isinstance(calculate_hospital_occupancy_rate(wards), float)


def test_occupancy_rate_does_not_modify_wards(wards):
    before = {k: dict(v) for k, v in wards.items()}
    calculate_hospital_occupancy_rate(wards)
    assert wards == before


def test_occupancy_rate_missing_key_raises_key_error():
    with pytest.raises(KeyError):
        calculate_hospital_occupancy_rate({"W1": {"name": "General"}})


def test_occupancy_rate_none_raises():
    with pytest.raises((AttributeError, TypeError)):
        calculate_hospital_occupancy_rate(None)
