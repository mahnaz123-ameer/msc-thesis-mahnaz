import pytest
from promotions import deactivate_voucher


def test_deactivate_active_voucher():
    vouchers = {"SAVE10": {"discount": 10, "active": True}}
    assert deactivate_voucher(vouchers, "SAVE10") == (True, "Voucher deactivated")
    assert vouchers["SAVE10"]["active"] is False


def test_deactivate_already_inactive_voucher():
    vouchers = {"SAVE10": {"active": False}}
    assert deactivate_voucher(vouchers, "SAVE10") == (True, "Voucher deactivated")
    assert vouchers["SAVE10"]["active"] is False


def test_deactivate_voucher_without_active_key():
    vouchers = {"SAVE10": {"discount": 10}}
    deactivate_voucher(vouchers, "SAVE10")
    assert vouchers["SAVE10"]["active"] is False
    assert vouchers["SAVE10"]["discount"] == 10


def test_deactivate_does_not_affect_other_vouchers():
    vouchers = {"A": {"active": True}, "B": {"active": True}}
    deactivate_voucher(vouchers, "A")
    assert vouchers["B"]["active"] is True


def test_deactivate_missing_voucher():
    vouchers = {"SAVE10": {"active": True}}
    assert deactivate_voucher(vouchers, "SAVE20") == (False, "Voucher not found")
    assert vouchers["SAVE10"]["active"] is True


def test_deactivate_code_case_sensitive():
    vouchers = {"SAVE10": {"active": True}}
    assert deactivate_voucher(vouchers, "save10") == (False, "Voucher not found")


def test_deactivate_empty_vouchers():
    assert deactivate_voucher({}, "X") == (False, "Voucher not found")


def test_deactivate_none_vouchers_raises():
    with pytest.raises(TypeError):
        deactivate_voucher(None, "SAVE10")


def test_deactivate_voucher_entry_not_dict_raises():
    with pytest.raises(TypeError):
        deactivate_voucher({"SAVE10": None}, "SAVE10")
