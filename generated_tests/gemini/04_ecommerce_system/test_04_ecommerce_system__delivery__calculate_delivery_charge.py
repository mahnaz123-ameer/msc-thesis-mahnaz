import pytest

from delivery import calculate_delivery_charge


def test_dhaka_base_rate_under_1kg():
    assert calculate_delivery_charge(0.5, "dhaka", subtotal=200) == 60


def test_chittagong_base_rate_under_1kg():
    assert calculate_delivery_charge(1, "chittagong", subtotal=200) == 120


def test_sylhet_base_rate_under_1kg():
    assert calculate_delivery_charge(0.8, "sylhet", subtotal=500) == 150


def test_other_zone_base_rate():
    assert calculate_delivery_charge(1, "other", subtotal=100) == 100


def test_international_base_rate():
    assert calculate_delivery_charge(1, "international", subtotal=1000) == 1500


def test_default_subtotal_parameter():
    assert calculate_delivery_charge(1, "dhaka") == 60


def test_weight_above_1kg_adds_surcharge():
    assert calculate_delivery_charge(3, "dhaka", subtotal=100) == 120


def test_fractional_weight_above_1kg_with_rounding():
    # 120 + (1.234 - 1) * 30 = 127.02
    assert calculate_delivery_charge(1.234, "chittagong", subtotal=0) == 127.02


def test_fractional_weight_rounding_to_two_decimals():
    # 60 + (1.1115 - 1) * 30 = 63.345 -> round(63.345, 2) == 63.34
    expected = round(60 + (1.1115 - 1) * 30, 2)
    assert calculate_delivery_charge(1.1115, "dhaka", subtotal=0) == expected


def test_zero_weight_returns_base_rate():
    assert calculate_delivery_charge(0, "dhaka", subtotal=100) == 60


def test_exact_1kg_has_no_extra_weight_charge():
    assert calculate_delivery_charge(1, "sylhet", subtotal=0) == 150


def test_free_delivery_at_exact_threshold_dhaka():
    assert calculate_delivery_charge(5, "dhaka", subtotal=500) == 0


def test_below_free_delivery_threshold_dhaka():
    assert calculate_delivery_charge(1, "dhaka", subtotal=499.99) == 60


def test_free_delivery_above_threshold_chittagong():
    assert calculate_delivery_charge(2, "chittagong", subtotal=800) == 0


def test_free_delivery_at_exact_threshold_sylhet():
    assert calculate_delivery_charge(4, "sylhet", subtotal=1000) == 0


def test_free_delivery_at_exact_threshold_international():
    assert calculate_delivery_charge(10, "international", subtotal=5000) == 0


def test_below_free_delivery_threshold_international():
    assert calculate_delivery_charge(1, "international", subtotal=4999) == 1500


def test_unknown_zone_uses_default_rate_and_threshold():
    assert calculate_delivery_charge(2, "rajshahi", subtotal=999) == 130
    assert calculate_delivery_charge(2, "rajshahi", subtotal=1000) == 0


def test_zone_is_case_sensitive():
    assert calculate_delivery_charge(1, "Dhaka", subtotal=600) == 100


def test_empty_string_zone_uses_defaults():
    assert calculate_delivery_charge(1, "", subtotal=0) == 100


def test_negative_weight_returns_none():
    assert calculate_delivery_charge(-1, "dhaka", subtotal=0) is None


def test_small_negative_weight_with_free_delivery_subtotal_returns_none():
    assert calculate_delivery_charge(-0.01, "dhaka", subtotal=1000) is None


def test_negative_subtotal_still_charges_delivery():
    assert calculate_delivery_charge(1, "dhaka", subtotal=-50) == 60


def test_invalid_weight_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_delivery_charge("2", "dhaka", subtotal=100)


def test_none_weight_raises_type_error():
    with pytest.raises(TypeError):
        calculate_delivery_charge(None, "dhaka", subtotal=100)


def test_invalid_subtotal_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_delivery_charge(1, "dhaka", subtotal="500")


def test_unhashable_zone_raises_type_error():
    with pytest.raises(TypeError):
        calculate_delivery_charge(1, ["dhaka"], subtotal=100)
