import pytest
from fare import is_minimum_fare_met


@pytest.mark.parametrize(
    "ride_type, fare, expected",
    [
        ("bike", 40, True),
        ("bike", 45, True),
        ("bike", 39, False),
        ("cng", 60, True),
        ("cng", 75, True),
        ("cng", 59, False),
        ("auto", 55, True),
        ("auto", 60, True),
        ("auto", 54, False),
        ("car", 100, True),
        ("car", 150, True),
        ("car", 99, False),
        ("premium", 200, True),
        ("premium", 250, True),
        ("premium", 199, False),
    ],
)
def test_is_minimum_fare_met_normal_cases(ride_type, fare, expected):
    assert is_minimum_fare_met(fare, ride_type) is expected


@pytest.mark.parametrize(
    "ride_type",
    [
        "unknown",
        "bus",
        "suv",
        "",
    ],
)
def test_is_minimum_fare_met_default_ride_type(ride_type):
    # Default minimum fare is 50 when ride_type is not in the dictionary
    assert is_minimum_fare_met(50, ride_type) is True
    assert is_minimum_fare_met(51, ride_type) is True
    assert is_minimum_fare_met(49, ride_type) is False


@pytest.mark.parametrize(
    "ride_type, fare",
    [
        ("bike", 0),
        ("car", -10),
        ("premium", float("-inf")),
        (None, 40),
    ],
)
def test_is_minimum_fare_met_edge_cases(ride_type, fare):
    # Handling edge cases like zero, negative fares, and non-string ride types safely
    if ride_type is None:
        # Default minimum is 50, 40 < 50
        assert is_minimum_fare_met(fare, ride_type) is False
    else:
        assert is_minimum_fare_met(fare, ride_type) is False
