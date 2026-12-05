import pytest
from cart import apply_coupon


def _coupons():
    return {
        "SAVE10": {"type": "percent", "value": 10, "active": True},
        "FLAT50": {"type": "flat", "value": 50, "active": True},
        "CAP": {"type": "percent", "value": 50, "max_discount": 100, "active": True},
        "MIN500": {"type": "flat", "value": 100, "min_order": 500, "active": True},
        "OLD": {"type": "flat", "value": 10, "active": False},
        "NOACTIVE": {"type": "flat", "value": 10},
    }


def test_percent_coupon():
    assert apply_coupon(200, "SAVE10", _coupons()) == (180.0, "Coupon applied")


def test_flat_coupon():
    assert apply_coupon(200, "FLAT50", _coupons()) == (150, "Coupon applied")


def test_percent_capped_by_max_discount():
    assert apply_coupon(1000, "CAP", _coupons()) == (900, "Coupon applied")


def test_percent_below_cap():
    assert apply_coupon(100, "CAP", _coupons()) == (50.0, "Coupon applied")


def test_invalid_coupon():
    assert apply_coupon(100, "NOPE", _coupons()) == (None, "Invalid coupon")


def test_coupon_code_case_sensitive():
    assert apply_coupon(100, "save10", _coupons()) == (None, "Invalid coupon")


def test_inactive_coupon():
    assert apply_coupon(100, "OLD", _coupons()) == (None, "Coupon expired")


def test_missing_active_defaults_to_expired():
    assert apply_coupon(100, "NOACTIVE", _coupons()) == (None, "Coupon expired")


def test_min_order_not_met():
    assert apply_coupon(499, "MIN500", _coupons()) == (None, "Minimum order 500 required")


def test_min_order_exactly_met():
    assert apply_coupon(500, "MIN500", _coupons()) == (400, "Coupon applied")


def test_flat_discount_larger_than_subtotal_floors_at_zero():
    assert apply_coupon(30, "FLAT50", _coupons()) == (0, "Coupon applied")


def test_rounding():
    coupons = {"C": {"type": "percent", "value": 33, "active": True}}
    assert apply_coupon(10.01, "C", coupons) == (round(10.01 - 10.01 * 0.33, 2), "Coupon applied")
    assert apply_coupon(10.01, "C", coupons)[0] == 6.71


def test_zero_subtotal_percent():
    assert apply_coupon(0, "SAVE10", _coupons()) == (0, "Coupon applied")


def test_100_percent():
    coupons = {"C": {"type": "percent", "value": 100, "active": True}}
    assert apply_coupon(250, "C", coupons) == (0, "Coupon applied")


def test_empty_coupons():
    assert apply_coupon(100, "SAVE10", {}) == (None, "Invalid coupon")


def test_non_percent_type_treated_as_flat():
    coupons = {"C": {"type": "fixed", "value": 20, "active": True}}
    assert apply_coupon(100, "C", coupons) == (80, "Coupon applied")


def test_missing_type_raises():
    coupons = {"C": {"value": 20, "active": True}}
    with pytest.raises(KeyError):
        apply_coupon(100, "C", coupons)


def test_missing_value_raises():
    coupons = {"C": {"type": "flat", "active": True}}
    with pytest.raises(KeyError):
        apply_coupon(100, "C", coupons)


def test_none_subtotal_raises():
    with pytest.raises(TypeError):
        apply_coupon(None, "SAVE10", _coupons())


def test_none_coupons_raises():
    with pytest.raises(TypeError):
        apply_coupon(100, "SAVE10", None)
