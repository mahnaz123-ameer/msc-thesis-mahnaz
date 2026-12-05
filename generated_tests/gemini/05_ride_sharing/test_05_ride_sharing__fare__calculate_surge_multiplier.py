import pytest
from fare import calculate_surge_multiplier


@pytest.mark.parametrize("active,drivers,expected", [
    (0, 5, 1.0),
    (4, 5, 1.0),
    (5, 5, 1.2),
    (7, 5, 1.2),
    (15, 10, 1.5),
    (19, 10, 1.5),
    (20, 10, 2.0),
    (29, 10, 2.0),
    (30, 10, 2.5),
    (100, 10, 2.5),
])
def test_calculate_surge_multiplier_tiers(active, drivers, expected):
    assert calculate_surge_multiplier(active, drivers) == expected


@pytest.mark.parametrize("drivers", [0, -1, -10])
def test_calculate_surge_multiplier_no_available_drivers(drivers):
    assert calculate_surge_multiplier(5, drivers) == 2.5


def test_calculate_surge_multiplier_invalid_type_raises():
    with pytest.raises(TypeError):
        calculate_surge_multiplier(None, 5)
