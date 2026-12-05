import pytest
from driver import calculate_level


@pytest.mark.parametrize("rides,expected", [
    (0, "Bronze"),
    (1, "Bronze"),
    (49, "Bronze"),
    (50, "Silver"),
    (100, "Silver"),
    (199, "Silver"),
    (200, "Gold"),
    (350, "Gold"),
    (499, "Gold"),
    (500, "Platinum"),
    (1500, "Platinum"),
])
def test_calculate_level_tiers_and_boundaries(rides, expected):
    assert calculate_level(rides) == expected


def test_calculate_level_negative_rides():
    assert calculate_level(-5) == "Bronze"


def test_calculate_level_invalid_type_raises():
    with pytest.raises(TypeError):
        calculate_level(None)
