import pytest
from cart import apply_coupon


def test_apply_percent_coupon_success():
    coupons = {"SAVE20": {"active": True, "type": "percent", "value": 20}}
    total, message = apply_coupon(100.0, "SAVE20", coupons)
    assert total == 80.0
    assert message == "Coupon applied"


def test_apply_fixed_coupon_success():
    coupons = {"FLAT15": {"active": True, "type": "fixed", "value": 15}}
    total, message = apply_coupon(100.0, "FLAT15", coupons)
    assert total == 85.0
    assert message == "Coupon applied"


def test_apply_percent_coupon_under_max_discount():
    coupons = {
        "SAVE10": {"active": True, "type": "percent", "value": 10, "max_discount": 50}
    }
    total, message = apply_coupon(100.0, "SAVE10", coupons)
    assert total == 90.0
    assert message == "Coupon applied"


def test_apply_percent_coupon_capped_by_max_discount():
    coupons = {
        "HALF": {"active": True, "type": "percent", "value": 50, "max_discount": 30}
    }
    total, message = apply_coupon(200.0, "HALF", coupons)
    assert total == 170.0
    assert message == "Coupon applied"


def test_apply_coupon_exact_min_order():
    coupons = {
        "MIN50": {"active": True, "type": "fixed", "value": 10, "min_order": 50}
    }
    total, message = apply_coupon(50.0, "MIN50", coupons)
    assert total == 40.0
    assert message == "Coupon applied"


def test_apply_coupon_below_min_order():
    coupons = {
        "MIN50": {"active": True, "type": "fixed", "value": 10, "min_order": 50}
    }
    total, message = apply_coupon(49.99, "MIN50", coupons)
    assert total is None
    assert message == "Minimum order 50 required"


def test_apply_coupon_invalid_code():
    coupons = {"SAVE10": {"active": True, "type": "percent", "value": 10}}
    total, message = apply_coupon(100.0, "UNKNOWN", coupons)
    assert total is None
    assert message == "Invalid coupon"


def test_apply_coupon_empty_coupons_dict():
    total, message = apply_coupon(100.0, "SAVE10", {})
    assert total is None
    assert message == "Invalid coupon"


def test_apply_coupon_case_sensitive():
    coupons = {"SAVE10": {"active": True, "type": "percent", "value": 10}}
    total, message = apply_coupon(100.0, "save10", coupons)
    assert total is None
    assert message == "Invalid coupon"


def test_apply_coupon_inactive():
    coupons = {"OLD": {"active": False, "type": "fixed", "value": 20}}
    total, message = apply_coupon(100.0, "OLD", coupons)
    assert total is None
    assert message == "Coupon expired"


def test_apply_coupon_missing_active_key_defaults_expired():
    coupons = {"NOACTIVE": {"type": "fixed", "value": 20}}
    total, message = apply_coupon(100.0, "NOACTIVE", coupons)
    assert total is None
    assert message == "Coupon expired"


def test_apply_fixed_coupon_exceeding_subtotal_clamps_to_zero():
    coupons = {"BIG": {"active": True, "type": "fixed", "value": 150}}
    total, message = apply_coupon(100.0, "BIG", coupons)
    assert total == 0
    assert message == "Coupon applied"


def test_apply_percent_coupon_over_100_percent_clamps_to_zero():
    coupons = {"OVER": {"active": True, "type": "percent", "value": 120}}
    total, message = apply_coupon(50.0, "OVER", coupons)
    assert total == 0
    assert message == "Coupon applied"


def test_apply_coupon_zero_subtotal_no_min_order():
    coupons = {"FREE": {"active": True, "type": "percent", "value": 25}}
    total, message = apply_coupon(0.0, "FREE", coupons)
    assert total == 0.0
    assert message == "Coupon applied"


def test_apply_coupon_zero_value_discount():
    coupons = {"ZERO": {"active": True, "type": "fixed", "value": 0}}
    total, message = apply_coupon(42.5, "ZERO", coupons)
    assert total == 42.5
    assert message == "Coupon applied"


def test_apply_percent_coupon_zero_max_discount():
    coupons = {
        "CAP0": {"active": True, "type": "percent", "value": 25, "max_discount": 0}
    }
    total, message = apply_coupon(80.0, "CAP0", coupons)
    assert total == 80.0
    assert message == "Coupon applied"


def test_apply_coupon_rounding_two_decimal_places():
    coupons = {"SAVE15": {"active": True, "type": "percent", "value": 15}}
    total, message = apply_coupon(33.33, "SAVE15", coupons)
    assert total == 28.33
    assert message == "Coupon applied"


def test_apply_coupon_none_code_not_in_coupons():
    coupons = {"SAVE10": {"active": True, "type": "percent", "value": 10}}
    total, message = apply_coupon(100.0, None, coupons)
    assert total is None
    assert message == "Invalid coupon"


def test_apply_coupon_none_coupons_raises_type_error():
    with pytest.raises(TypeError):
        apply_coupon(100.0, "SAVE10", None)


def test_apply_coupon_unhashable_code_raises_type_error():
    coupons = {"SAVE10": {"active": True, "type": "percent", "value": 10}}
    with pytest.raises(TypeError):
        apply_coupon(100.0, ["SAVE10"], coupons)


def test_apply_coupon_missing_type_key_raises_key_error():
    coupons = {"BROKEN": {"active": True, "value": 10}}
    with pytest.raises(KeyError):
        apply_coupon(100.0, "BROKEN", coupons)


def test_apply_coupon_missing_value_key_raises_key_error():
    coupons = {"BROKEN": {"active": True, "type": "percent"}}
    with pytest.raises(KeyError):
        apply_coupon(100.0, "BROKEN", coupons)


def test_apply_coupon_invalid_subtotal_type_raises_type_error():
    coupons = {"SAVE10": {"active": True, "type": "percent", "value": 10}}
    with pytest.raises(TypeError):
        apply_coupon("100", "SAVE10", coupons)


def test_apply_coupon_invalid_value_type_raises_type_error():
    coupons = {"BADVAL": {"active": True, "type": "fixed", "value": "10"}}
    with pytest.raises(TypeError):
        apply_coupon(100.0, "BADVAL", coupons)


def test_apply_coupon_non_dict_coupon_entry_raises_attribute_error():
    coupons = {"BADENTRY": None}
    with pytest.raises(AttributeError):
        apply_coupon(100.0, "BADENTRY", coupons)
