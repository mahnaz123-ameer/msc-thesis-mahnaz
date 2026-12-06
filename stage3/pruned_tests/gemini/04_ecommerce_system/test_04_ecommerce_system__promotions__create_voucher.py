import pytest
from promotions import create_voucher


def test_create_voucher_percent_defaults():
    vouchers = {}
    ok, msg = create_voucher(vouchers, "SAVE10", "percent", 10)
    assert ok is True
    assert msg == "Voucher created"
    assert vouchers["SAVE10"] == {
        "type": "percent",
        "value": 10,
        "min_order": 0,
        "max_discount": None,
        "max_uses": None,
        "used_count": 0,
        "active": True,
    }


def test_create_voucher_fixed_with_limits():
    vouchers = {}
    ok, msg = create_voucher(
        vouchers, "FLAT50", "fixed", 50, min_order=200, max_uses=100, max_discount=50
    )
    assert ok is True
    assert vouchers["FLAT50"]["min_order"] == 200
    assert vouchers["FLAT50"]["max_uses"] == 100
    assert vouchers["FLAT50"]["max_discount"] == 50


def test_create_voucher_duplicate_code():
    vouchers = {"SAVE10": {"type": "percent"}}
    ok, msg = create_voucher(vouchers, "SAVE10", "percent", 10)
    assert ok is False
    assert msg == "Voucher code already exists"


def test_create_voucher_invalid_type():
    vouchers = {}
    ok, msg = create_voucher(vouchers, "BAD", "bogo", 10)
    assert ok is False
    assert msg == "Invalid discount type"


@pytest.mark.parametrize("val", [0, -5, -0.01])
def test_create_voucher_non_positive_value(val):
    vouchers = {}
    ok, msg = create_voucher(vouchers, "BADVAL", "fixed", val)
    assert ok is False
    assert msg == "Discount value must be positive"
