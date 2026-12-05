import pytest
from fare import calculate_distance_fare


@pytest.mark.parametrize(
    "ride_type, rate",
    [("bike", 12), ("cng", 15), ("auto", 14), ("car", 25), ("premium", 40)],
)
def test_distance_fare_known_types(ride_type, rate):
    assert calculate_distance_fare(10, ride_type) == 10 * rate


def test_distance_fare_car_example():
    assert calculate_distance_fare(5, "car") == 125


def test_distance_fare_fractional_distance():
    assert calculate_distance_fare(2.5, "bike") == 30.0


def test_distance_fare_rounding_to_two_decimals():
    assert calculate_distance_fare(1.234, "cng") == 18.51


def test_distance_fare_very_small_distance():
    assert calculate_distance_fare(0.001, "bike") == 0.01


def test_distance_fare_large_distance():
    assert calculate_distance_fare(1000, "premium") == 40000


def test_distance_fare_unknown_type_defaults_to_15():
    assert calculate_distance_fare(10, "boat") == 150


def test_distance_fare_none_type_defaults():
    assert calculate_distance_fare(2, None) == 30


def test_distance_fare_case_sensitive_type():
    assert calculate_distance_fare(10, "CAR") == 150


def test_distance_fare_zero_distance_returns_none():
    assert calculate_distance_fare(0, "car") is None


def test_distance_fare_negative_distance_returns_none():
    assert calculate_distance_fare(-5, "car") is None


def test_distance_fare_none_distance_raises_type_error():
    with pytest.raises(TypeError):
        calculate_distance_fare(None, "car")


def test_distance_fare_string_distance_raises_type_error():
    with pytest.raises(TypeError):
        calculate_distance_fare("10", "car")


def test_distance_fare_unhashable_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_distance_fare(10, ["car"])
