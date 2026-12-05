import pytest
from fare import apply_promo_code


def _promos():
    return {
        "SAVE20": {"active": True, "type": "percent", "value": 20, "min_fare": 100, "max_discount": 50},
        "PCT_NO_CAP": {"active": True, "type": "percent", "value": 10},
        "FLAT30": {"active": True, "type": "flat", "value": 30, "min_fare": 50},
        "EXPIRED": {"active": False, "type": "flat", "value": 20},
    }


def test_apply_promo_code_percent_uncapped_and_capped():
    promos = _promos()
    fare, msg = apply_promo_code(200, "SAVE20", promos)
    assert fare == 160.0
    assert msg == "Promo applied"

    fare_capped, msg2 = apply_promo_code(500, "SAVE20", promos)
    assert fare_capped == 450.0
    assert msg2 == "Promo applied"


def test_apply_promo_code_percent_without_max_discount():
    promos = _promos()
    fare, msg = apply_promo_code(155, "PCT_NO_CAP", promos)
    assert fare == 139.5
    assert msg == "Promo applied"


def test_apply_promo_code_flat_and_clamp_to_zero():
    promos = _promos()
    fare, msg = apply_promo_code(80, "FLAT30", promos)
    assert fare == 50
    assert msg == "Promo applied"

    promos["HUGE"] = {"active": True, "type": "flat", "value": 500}
    fare_zero, msg_zero = apply_promo_code(50, "HUGE", promos)
    assert fare_zero == 0
    assert msg_zero == "Promo applied"


def test_apply_promo_code_invalid_code():
    fare, msg = apply_promo_code(100, "NOPE", _promos())
    assert fare is None
    assert msg == "Invalid promo code"


def test_apply_promo_code_expired():
    fare, msg = apply_promo_code(100, "EXPIRED", _promos())
    assert fare is None
    assert msg == "Promo code expired"


def test_apply_promo_code_below_min_fare():
    fare, msg = apply_promo_code(99, "SAVE20", _promos())
    assert fare is None
    assert msg == "Minimum fare 100 required"
