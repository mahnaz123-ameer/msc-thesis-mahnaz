import pytest
from fare import calculate_total_fare


def test_calculate_total_fare_known_types():
    # bike: base 25, dist 12/km, time 1.5/min => (25 + 60 + 15) * 1.0 = 100.0
    assert calculate_total_fare("bike", 5, 10) == 100.0
    # car: base 80, dist 25/km, time 3/min => (80 + 50 + 30) * 1.5 = 240.0
    assert calculate_total_fare("car", 2, 10, 1.5) == 240.0
    # premium: base 150, dist 40/km, time 5/min
    assert calculate_total_fare("premium", 1, 2, 1.0) == 200.0


def test_calculate_total_fare_unknown_type_uses_defaults():
    # default: base 40, dist 15/km, time 2/min => (40 + 30 + 10) * 1.0 = 80
    assert calculate_total_fare("helicopter", 2, 5) == 80.0


def test_calculate_total_fare_zero_duration_and_surge_clamp():
    assert calculate_total_fare("cng", 2, 0) == 70.0
    # surge 0 -> total < base -> clamped to base (40)
    assert calculate_total_fare("cng", 2, 5, surge_multiplier=0) == 40


@pytest.mark.parametrize("dist,dur", [
    (0, 10),
    (-3, 10),
    (5, -1),
    (0, -1),
])
def test_calculate_total_fare_invalid_distance_or_duration(dist, dur):
    assert calculate_total_fare("bike", dist, dur) is None
