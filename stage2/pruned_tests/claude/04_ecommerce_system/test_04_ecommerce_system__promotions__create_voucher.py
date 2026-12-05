import pytest
from promotions import create_voucher


def test_create_percent_voucher_defaults():
    vouchers = {}
    assert create_voucher(vouchers, "SAVE10", "percent", 10) == (True, "Voucher created")
    assert vouchers["SAVE10"] == {
        "type": "percent",
        "value": 10,
        "min_order": 0,
        "max_discount": None,
        "max_uses": None,
        "used_count": 0,
        "active": True,
    }


def test_create_fixed_voucher_with_options():
    vouchers = {}
    assert create_voucher(vouchers, "FLAT200", "fixed", 200, min_order=1000, max_uses=5, max_discount=200)[0] is True
    v = vouchers["FLAT200"]
    assert v["type"] == "fixed"
    assert v["min_order"] == 1000
    assert v["max_uses"] == 5
    assert v["max_discount"] == 200


def test_duplicate_code():
    vouchers = {"SAVE10": {"value": 10}}
    assert create_voucher(vouchers, "SAVE10", "percent", 20) == (False, "Voucher code already exists")
    assert vouchers["SAVE10"] == {"value": 10}


def test_codes_are_case_sensitive():
    vouchers = {}
    create_voucher(vouchers, "save10", "percent", 10)
    assert create_voucher(vouchers, "SAVE10", "percent", 10)[0] is True


@pytest.mark.parametrize("dtype", ["Percent", "FIXED", "amount", "", None])
def test_invalid_discount_type(dtype):
    vouchers = {}
    assert create_voucher(vouchers, "X", dtype, 10) == (False, "Invalid discount type")
    assert vouchers == {}


def test_zero_value():
    assert create_voucher({}, "X", "fixed", 0) == (False, "Discount value must be positive")


def test_negative_value():
    assert create_voucher({}, "X", "percent", -5) == (False, "Discount value must be positive")


def test_validation_order():
    assert create_voucher({"X": {}}, "X", "bad", -1) == (False, "Voucher code already exists")
    assert create_voucher({}, "X", "bad", -1) == (False, "Invalid discount type")


def test_non_numeric_value_raises():
    with pytest.raises(TypeError):
        create_voucher({}, "X", "fixed", "100")
