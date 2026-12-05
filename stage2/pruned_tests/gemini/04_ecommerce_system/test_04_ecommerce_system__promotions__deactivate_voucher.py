from promotions import deactivate_voucher
import pytest


def test_deactivate_voucher_success():
    # Normal case: existing active voucher
    vouchers = {
        "SAVE10": {"active": True, "discount": 10}
    }
    success, message = deactivate_voucher(vouchers, "SAVE10")
    
    assert success is True
    assert message == "Voucher deactivated"
    assert vouchers["SAVE10"]["active"] is False


def test_deactivate_voucher_already_inactive():
    # Edge case: voucher already inactive
    vouchers = {
        "SAVE10": {"active": False, "discount": 10}
    }
    success, message = deactivate_voucher(vouchers, "SAVE10")
    
    assert success is True
    assert message == "Voucher deactivated"
    assert vouchers["SAVE10"]["active"] is False


def test_deactivate_voucher_not_found():
    # Invalid input: voucher code does not exist in dictionary
    vouchers = {
        "SAVE10": {"active": True, "discount": 10}
    }
    success, message = deactivate_voucher(vouchers, "INVALID")
    
    assert success is False
    assert message == "Voucher not found"


def test_deactivate_voucher_empty_dict():
    # Edge case: empty vouchers dictionary
    vouchers = {}
    success, message = deactivate_voucher(vouchers, "SAVE10")
    
    assert success is False
    assert message == "Voucher not found"


def test_deactivate_voucher_none_code():
    # Invalid input: code is None
    vouchers = {
        "SAVE10": {"active": True, "discount": 10}
    }
    success, message = deactivate_voucher(vouchers, None)
    
    assert success is False
    assert message == "Voucher not found"
