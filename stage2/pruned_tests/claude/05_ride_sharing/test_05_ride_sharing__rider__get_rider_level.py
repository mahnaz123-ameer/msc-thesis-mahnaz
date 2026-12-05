import pytest
from rider import get_rider_level


def riders_with(total):
    return {"u1": {"total_rides": total}}


@pytest.mark.parametrize("total,expected", [
    (0, "New"),
    (1, "New"),
    (9, "New"),
    (10, "Regular"),
    (25, "Regular"),
    (49, "Regular"),
    (50, "Frequent"),
    (100, "Frequent"),
    (149, "Frequent"),
    (150, "VIP"),
    (151, "VIP"),
    (10000, "VIP"),
])
def test_levels_and_boundaries(total, expected):
    assert get_rider_level(riders_with(total), "u1") == expected


def test_unknown_rider_returns_none():
    assert get_rider_level(riders_with(5), "u2") is None


def test_empty_riders_returns_none():
    assert get_rider_level({}, "u1") is None


def test_negative_total_is_new():
    assert get_rider_level(riders_with(-5), "u1") == "New"


def test_float_total():
    assert get_rider_level(riders_with(9.5), "u1") == "New"
    assert get_rider_level(riders_with(49.9), "u1") == "Regular"


def test_does_not_modify_riders():
    riders = riders_with(20)
    get_rider_level(riders, "u1")
    assert riders == {"u1": {"total_rides": 20}}


def test_missing_total_rides_raises():
    with pytest.raises(KeyError):
        get_rider_level({"u1": {}}, "u1")


def test_string_total_raises():
    with pytest.raises(TypeError):
        get_rider_level(riders_with("20"), "u1")


def test_none_riders_raises():
    with pytest.raises(TypeError):
        get_rider_level(None, "u1")
