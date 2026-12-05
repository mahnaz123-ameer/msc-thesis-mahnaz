import pytest
from delivery import estimate_delivery_days


@pytest.mark.parametrize(
    "zone, expected",
    [("dhaka", 1), ("chittagong", 2), ("sylhet", 3), ("other", 4), ("international", 14)],
)
def test_standard_days_known_zones(zone, expected):
    assert estimate_delivery_days(zone) == expected


@pytest.mark.parametrize(
    "zone, expected",
    [("dhaka", 1), ("chittagong", 1), ("sylhet", 1), ("other", 2), ("international", 7)],
)
def test_express_days_known_zones(zone, expected):
    assert estimate_delivery_days(zone, is_express=True) == expected


def test_unknown_zone_standard_defaults_to_five():
    assert estimate_delivery_days("mars") == 5


def test_unknown_zone_express():
    assert estimate_delivery_days("mars", True) == 2


def test_express_never_below_one_day():
    assert estimate_delivery_days("dhaka", True) >= 1


def test_zone_lookup_is_case_sensitive():
    assert estimate_delivery_days("Dhaka") == 5


def test_empty_zone_uses_default():
    assert estimate_delivery_days("") == 5


def test_none_zone_uses_default():
    assert estimate_delivery_days(None) == 5


def test_explicit_false_express_is_standard():
    assert estimate_delivery_days("international", False) == 14


def test_unhashable_zone_raises():
    with pytest.raises(TypeError):
        estimate_delivery_days(["dhaka"])
