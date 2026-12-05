import pytest
from fare import apply_promo_code


def test_percent_discount():
    promos = {"P10": {"active": True, "type": "percent", "value": 10}}
    assert apply_promo_code(100, "P10", promos) == (90.0, "Promo applied")


def test_percent_capped_by_max_discount():
    promos = {"P50": {"active": True, "type": "percent", "value": 50, "max_discount": 20}}
    assert apply_promo_code(100, "P50", promos) == (80.0, "Promo applied")


def test_percent_below_cap():
    promos = {"P50": {"active": True, "type": "percent", "value": 10, "max_discount": 20}}
    assert apply_promo_code(100, "P50", promos) == (90.0, "Promo applied")


def test_flat_discount():
    promos = {"F5": {"active": True, "type": "flat", "value": 5}}
    assert apply_promo_code(20, "F5", promos) == (15, "Promo applied")


def test_flat_discount_not_below_zero():
    promos = {"F50": {"active": True, "type": "flat", "value": 50}}
    assert apply_promo_code(20, "F50", promos) == (0, "Promo applied")


def test_rounding():
    promos = {"P": {"active": True, "type": "percent", "value": 33}}
    new_fare, _ = apply_promo_code(10.0, "P", promos)
    assert new_fare == 6.7


def test_invalid_code():
    assert apply_promo_code(100, "NOPE", {}) == (None, "Invalid promo code")


def test_inactive_code():
    promos = {"OLD": {"active": False, "type": "flat", "value": 5}}
    assert apply_promo_code(100, "OLD", promos) == (None, "Promo code expired")


def test_missing_active_flag_treated_expired():
    promos = {"X": {"type": "flat", "value": 5}}
    assert apply_promo_code(100, "X", promos) == (None, "Promo code expired")


def test_min_fare_not_met():
    promos = {"M": {"active": True, "type": "flat", "value": 5, "min_fare": 30}}
    assert apply_promo_code(20, "M", promos) == (None, "Minimum fare 30 required")


def test_min_fare_exactly_met():
    promos = {"M": {"active": True, "type": "flat", "value": 5, "min_fare": 30}}
    assert apply_promo_code(30, "M", promos) == (25, "Promo applied")


def test_hundred_percent():
    promos = {"FREE": {"active": True, "type": "percent", "value": 100}}
    assert apply_promo_code(42.5, "FREE", promos) == (0.0, "Promo applied")


def test_zero_fare():
    promos = {"F": {"active": True, "type": "flat", "value": 5}}
    assert apply_promo_code(0, "F", promos) == (0, "Promo applied")


def test_missing_type_raises():
    with pytest.raises(KeyError):
        apply_promo_code(100, "X", {"X": {"active": True, "value": 5}})


def test_none_fare_raises():
    promos = {"F": {"active": True, "type": "flat", "value": 5}}
    with pytest.raises(TypeError):
        apply_promo_code(None, "F", promos)
