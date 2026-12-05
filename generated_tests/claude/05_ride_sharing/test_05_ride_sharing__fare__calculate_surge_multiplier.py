import pytest
from fare import calculate_surge_multiplier


@pytest.mark.parametrize("rides,drivers,expected", [
    (0, 10, 1.0),
    (5, 10, 1.0),
    (9, 10, 1.0),
    (10, 10, 1.2),
    (14, 10, 1.2),
    (15, 10, 1.5),
    (19, 10, 1.5),
    (20, 10, 2.0),
    (29, 10, 2.0),
    (30, 10, 2.5),
    (100, 10, 2.5),
])
def test_ratio_tiers(rides, drivers, expected):
    assert calculate_surge_multiplier(rides, drivers) == expected


def test_zero_drivers_max_surge():
    assert calculate_surge_multiplier(5, 0) == 2.5


def test_zero_drivers_zero_rides():
    assert calculate_surge_multiplier(0, 0) == 2.5


def test_negative_drivers_max_surge():
    assert calculate_surge_multiplier(5, -3) == 2.5


def test_float_inputs():
    assert calculate_surge_multiplier(1.49, 1.0) == 1.2


def test_negative_rides_no_surge():
    assert calculate_surge_multiplier(-5, 10) == 1.0


def test_none_drivers_raises():
    with pytest.raises(TypeError):
        calculate_surge_multiplier(5, None)


def test_string_rides_raises():
    with pytest.raises(TypeError):
        calculate_surge_multiplier("5", 10)
