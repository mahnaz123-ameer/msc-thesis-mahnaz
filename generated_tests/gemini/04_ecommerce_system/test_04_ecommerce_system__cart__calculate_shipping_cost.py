import pytest

from cart import calculate_shipping_cost


def test_default_zone_under_weight_limit():
    assert calculate_shipping_cost(200, 3) == 60


def test_local_zone_under_weight_limit():
    assert calculate_shipping_cost(500, 2.5, zone="local") == 60


def test_domestic_zone_under_weight_limit():
    assert calculate_shipping_cost(500, 4, zone="domestic") == 120


def test_international_zone_under_weight_limit():
    assert calculate_shipping_cost(500, 1, zone="international") == 500


def test_local_zone_over_weight_limit():
    assert calculate_shipping_cost(100, 8, zone="local") == 120


def test_domestic_zone_over_weight_limit():
    assert calculate_shipping_cost(300, 7.5, zone="domestic") == 170.0


def test_international_zone_over_weight_limit():
    assert calculate_shipping_cost(900, 10, zone="international") == 600


def test_free_shipping_at_exact_subtotal_threshold():
    assert calculate_shipping_cost(1000, 10, zone="international") == 0


def test_free_shipping_above_subtotal_threshold():
    assert calculate_shipping_cost(1500.75, 25, zone="domestic") == 0


def test_just_below_free_shipping_threshold():
    assert calculate_shipping_cost(999.99, 5, zone="local") == 60


def test_exact_weight_threshold_no_surcharge():
    assert calculate_shipping_cost(100, 5, zone="domestic") == 120


def test_just_above_weight_threshold_rounding():
    assert calculate_shipping_cost(100, 5.1234, zone="local") == 62.47


def test_zero_subtotal_and_zero_weight():
    assert calculate_shipping_cost(0, 0, zone="local") == 60


def test_negative_subtotal_applies_shipping():
    assert calculate_shipping_cost(-50, 3, zone="domestic") == 120


def test_negative_weight_no_surcharge():
    assert calculate_shipping_cost(100, -2, zone="local") == 60


def test_unknown_zone_falls_back_to_local_rate():
    assert calculate_shipping_cost(100, 3, zone="express") == 60


def test_none_zone_falls_back_to_local_rate():
    assert calculate_shipping_cost(100, 6, zone=None) == 80


def test_invalid_subtotal_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_shipping_cost("100", 3)


def test_none_subtotal_raises_type_error():
    with pytest.raises(TypeError):
        calculate_shipping_cost(None, 3)


def test_invalid_weight_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_shipping_cost(100, "5")


def test_none_weight_raises_type_error():
    with pytest.raises(TypeError):
        calculate_shipping_cost(100, None)


def test_unhashable_zone_raises_type_error():
    with pytest.raises(TypeError):
        calculate_shipping_cost(100, 3, zone=["local"])
