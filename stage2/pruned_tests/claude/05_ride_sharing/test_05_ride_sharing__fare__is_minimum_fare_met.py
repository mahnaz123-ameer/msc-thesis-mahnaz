import pytest
from fare import is_minimum_fare_met


@pytest.mark.parametrize(
    "ride_type, minimum",
    [("bike", 40), ("cng", 60), ("auto", 55), ("car", 100), ("premium", 200)],
)
def test_fare_exactly_at_minimum_is_met(ride_type, minimum):
    assert is_minimum_fare_met(minimum, ride_type) is True


@pytest.mark.parametrize(
    "ride_type, minimum",
    [("bike", 40), ("cng", 60), ("auto", 55), ("car", 100), ("premium", 200)],
)
def test_fare_just_below_minimum_not_met(ride_type, minimum):
    assert is_minimum_fare_met(minimum - 0.01, ride_type) is False


def test_fare_above_minimum_is_met():
    assert is_minimum_fare_met(150, "car") is True


def test_fare_below_minimum_not_met():
    assert is_minimum_fare_met(30, "bike") is False


def test_unknown_type_uses_default_50():
    assert is_minimum_fare_met(50, "boat") is True
    assert is_minimum_fare_met(49.99, "boat") is False


def test_none_type_uses_default():
    assert is_minimum_fare_met(50, None) is True


def test_type_is_case_sensitive():
    assert is_minimum_fare_met(60, "PREMIUM") is True


def test_zero_fare_not_met():
    assert is_minimum_fare_met(0, "bike") is False


def test_negative_fare_not_met():
    assert is_minimum_fare_met(-100, "car") is False


def test_none_fare_raises_type_error():
    with pytest.raises(TypeError):
        is_minimum_fare_met(None, "car")


def test_string_fare_raises_type_error():
    with pytest.raises(TypeError):
        is_minimum_fare_met("100", "car")


def test_unhashable_type_raises_type_error():
    with pytest.raises(TypeError):
        is_minimum_fare_met(100, ["car"])
