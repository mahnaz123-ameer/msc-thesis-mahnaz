import pytest
from rider import get_rider_level


@pytest.mark.parametrize("total_rides,expected", [
    (0, "New"),
    (9, "New"),
    (10, "Regular"),
    (49, "Regular"),
    (50, "Frequent"),
    (149, "Frequent"),
    (150, "VIP"),
    (300, "VIP"),
])
def test_get_rider_level_tiers(total_rides, expected):
    riders = {"U1": {"total_rides": total_rides}}
    assert get_rider_level(riders, "U1") == expected


def test_get_rider_level_not_found():
    assert get_rider_level({}, "U1") is None


def test_get_rider_level_missing_key_raises():
    with pytest.raises(KeyError):
        get_rider_level({"U1": {}}, "U1")
