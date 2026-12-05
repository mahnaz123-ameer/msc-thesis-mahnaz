import pytest
from safety import is_ride_duration_suspicious


def test_is_ride_duration_suspicious_true_and_false():
    # 100 km in 60 mins => 100 km/h > 80
    assert is_ride_duration_suspicious(60, 100) is True
    # 60 km in 60 mins => 60 km/h <= 80
    assert is_ride_duration_suspicious(60, 60) is False
    # Exact boundary: 80 km in 60 mins => 80 km/h (not > 80)
    assert is_ride_duration_suspicious(60, 80) is False


def test_is_ride_duration_suspicious_custom_max_speed():
    assert is_ride_duration_suspicious(30, 30, max_speed_kmh=50) is True
    assert is_ride_duration_suspicious(30, 20, max_speed_kmh=50) is False


@pytest.mark.parametrize("dur,dist", [(0, 10), (-5, 10), (10, 0), (10, -3)])
def test_is_ride_duration_suspicious_non_positive(dur, dist):
    assert is_ride_duration_suspicious(dur, dist) is False
