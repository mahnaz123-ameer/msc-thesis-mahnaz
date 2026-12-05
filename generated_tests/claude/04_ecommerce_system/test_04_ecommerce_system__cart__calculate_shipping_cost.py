import pytest
from cart import calculate_shipping_cost


def test_free_shipping_at_threshold():
    assert calculate_shipping_cost(1000, 10) == 0


def test_free_shipping_above_threshold():
    assert calculate_shipping_cost(5000, 100, "international") == 0


def test_just_below_threshold_charged():
    assert calculate_shipping_cost(999.99, 1) == 60


def test_default_zone_local():
    assert calculate_shipping_cost(100, 1) == 60


@pytest.mark.parametrize("zone,expected", [
    ("local", 60), ("domestic", 120), ("international", 500),
])
def test_zone_rates(zone, expected):
    assert calculate_shipping_cost(100, 2, zone) == expected


def test_unknown_zone_falls_back_to_local():
    assert calculate_shipping_cost(100, 2, "mars") == 60


def test_zone_case_sensitive():
    assert calculate_shipping_cost(100, 2, "Domestic") == 60


def test_weight_exactly_5_no_surcharge():
    assert calculate_shipping_cost(100, 5) == 60


def test_weight_surcharge():
    assert calculate_shipping_cost(100, 10) == 60 + 5 * 20


def test_weight_surcharge_domestic():
    assert calculate_shipping_cost(100, 7, "domestic") == 160


def test_fractional_weight_surcharge():
    assert calculate_shipping_cost(100, 5.5) == 70.0


def test_fractional_rounding():
    assert calculate_shipping_cost(100, 5.123) == round(60 + 0.123 * 20, 2)


def test_zero_weight():
    assert calculate_shipping_cost(100, 0) == 60


def test_negative_subtotal_charged():
    assert calculate_shipping_cost(-50, 1) == 60


def test_none_subtotal_raises():
    with pytest.raises(TypeError):
        calculate_shipping_cost(None, 1)


def test_none_weight_raises():
    with pytest.raises(TypeError):
        calculate_shipping_cost(100, None)
