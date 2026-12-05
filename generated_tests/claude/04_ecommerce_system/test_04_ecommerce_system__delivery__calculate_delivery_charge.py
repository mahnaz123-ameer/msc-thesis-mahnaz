import pytest
from delivery import calculate_delivery_charge


@pytest.mark.parametrize("zone,expected", [
    ("dhaka", 60), ("chittagong", 120), ("sylhet", 150), ("other", 100), ("international", 1500),
])
def test_base_rates(zone, expected):
    assert calculate_delivery_charge(1, zone) == expected


def test_unknown_zone_default_rate():
    assert calculate_delivery_charge(1, "rajshahi") == 100


def test_weight_surcharge():
    assert calculate_delivery_charge(3, "dhaka") == 60 + 2 * 30


def test_fractional_weight():
    assert calculate_delivery_charge(1.5, "dhaka") == 75.0


def test_weight_exactly_one_no_surcharge():
    assert calculate_delivery_charge(1, "sylhet") == 150


def test_zero_weight():
    assert calculate_delivery_charge(0, "dhaka") == 60


def test_negative_weight_returns_none():
    assert calculate_delivery_charge(-0.1, "dhaka") is None


def test_negative_weight_checked_before_free_threshold():
    assert calculate_delivery_charge(-1, "dhaka", subtotal=10000) is None


@pytest.mark.parametrize("zone,threshold", [
    ("dhaka", 500), ("chittagong", 800), ("sylhet", 1000), ("international", 5000),
])
def test_free_delivery_at_threshold(zone, threshold):
    assert calculate_delivery_charge(10, zone, subtotal=threshold) == 0


@pytest.mark.parametrize("zone,threshold", [
    ("dhaka", 500), ("chittagong", 800), ("sylhet", 1000), ("international", 5000),
])
def test_below_threshold_charged(zone, threshold):
    assert calculate_delivery_charge(1, zone, subtotal=threshold - 1) > 0


def test_unknown_zone_threshold_1000():
    assert calculate_delivery_charge(1, "other", subtotal=1000) == 0
    assert calculate_delivery_charge(1, "other", subtotal=999) == 100


def test_rounding():
    assert calculate_delivery_charge(1.333, "dhaka") == round(60 + 0.333 * 30, 2)


def test_default_subtotal_zero():
    assert calculate_delivery_charge(1, "dhaka") == calculate_delivery_charge(1, "dhaka", 0)


def test_zone_case_sensitive():
    assert calculate_delivery_charge(1, "Dhaka") == 100


def test_none_weight_raises():
    with pytest.raises(TypeError):
        calculate_delivery_charge(None, "dhaka")


def test_string_subtotal_raises():
    with pytest.raises(TypeError):
        calculate_delivery_charge(1, "dhaka", subtotal="100")
