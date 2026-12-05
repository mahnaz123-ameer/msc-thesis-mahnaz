import pytest
from fare import calculate_base_fare


@pytest.mark.parametrize(
    "ride_type, expected",
    [("bike", 25), ("cng", 40), ("auto", 35), ("car", 80), ("premium", 150)],
)
def test_base_fare_known_ride_types(ride_type, expected):
    assert calculate_base_fare(ride_type) == expected


def test_base_fare_bike():
    assert calculate_base_fare("bike") == 25


def test_base_fare_premium_is_highest():
    types = ["bike", "cng", "auto", "car", "premium"]
    assert max(types, key=calculate_base_fare) == "premium"


def test_base_fare_unknown_type_defaults_to_40():
    assert calculate_base_fare("helicopter") == 40


def test_base_fare_empty_string_defaults():
    assert calculate_base_fare("") == 40


def test_base_fare_is_case_sensitive():
    assert calculate_base_fare("CAR") == 40
    assert calculate_base_fare("Bike") == 40


def test_base_fare_whitespace_not_stripped():
    assert calculate_base_fare(" car ") == 40


def test_base_fare_none_defaults():
    assert calculate_base_fare(None) == 40


def test_base_fare_integer_defaults():
    assert calculate_base_fare(123) == 40


def test_base_fare_returns_int():
    assert isinstance(calculate_base_fare("car"), int)


def test_base_fare_unhashable_raises_type_error():
    with pytest.raises(TypeError):
        calculate_base_fare(["car"])


def test_base_fare_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        calculate_base_fare()
