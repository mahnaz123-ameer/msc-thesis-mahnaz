import pytest
from fare import calculate_time_fare


@pytest.mark.parametrize(
    "ride_type, rate",
    [("bike", 1.5), ("cng", 2), ("auto", 1.8), ("car", 3), ("premium", 5)],
)
def test_time_fare_known_types(ride_type, rate):
    assert calculate_time_fare(10, ride_type) == round(10 * rate, 2)


def test_time_fare_car_example():
    assert calculate_time_fare(20, "car") == 60


def test_time_fare_bike_fractional_rate():
    assert calculate_time_fare(7, "bike") == 10.5


def test_time_fare_auto_rounding():
    assert calculate_time_fare(3, "auto") == 5.4


def test_time_fare_fractional_minutes_rounded():
    assert calculate_time_fare(1.333, "car") == 4.0


def test_time_fare_zero_duration_returns_zero():
    assert calculate_time_fare(0, "car") == 0


def test_time_fare_unknown_type_defaults_to_2():
    assert calculate_time_fare(10, "rickshaw") == 20


def test_time_fare_none_type_defaults():
    assert calculate_time_fare(5, None) == 10


def test_time_fare_case_sensitive_type():
    assert calculate_time_fare(10, "Premium") == 20


def test_time_fare_large_duration():
    assert calculate_time_fare(600, "premium") == 3000


def test_time_fare_negative_duration_returns_none():
    assert calculate_time_fare(-1, "car") is None


def test_time_fare_small_negative_duration_returns_none():
    assert calculate_time_fare(-0.01, "bike") is None


def test_time_fare_none_duration_raises_type_error():
    with pytest.raises(TypeError):
        calculate_time_fare(None, "car")


def test_time_fare_string_duration_raises_type_error():
    with pytest.raises(TypeError):
        calculate_time_fare("10", "car")


def test_time_fare_unhashable_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_time_fare(10, {"car": 1})
