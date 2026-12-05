import pytest
from transactions import check_daily_limit


def txn(t, amount):
    return {"type": t, "amount": amount, "description": ""}


def test_within_limit_no_history():
    assert check_daily_limit({}, "A1", 1000) is True


def test_exactly_at_limit():
    h = {"A1": [txn("withdrawal", 40000)]}
    assert check_daily_limit(h, "A1", 10000) is True


def test_exceeds_limit():
    h = {"A1": [txn("withdrawal", 40000)]}
    assert check_daily_limit(h, "A1", 10001) is False


def test_transfer_out_counted():
    h = {"A1": [txn("transfer_out", 49000)]}
    assert check_daily_limit(h, "A1", 2000) is False


def test_deposits_and_debits_not_counted():
    h = {"A1": [txn("deposit", 100000), txn("debit", 100000), txn("transfer_in", 100000)]}
    assert check_daily_limit(h, "A1", 50000) is True


def test_custom_limit():
    h = {"A1": [txn("withdrawal", 500)]}
    assert check_daily_limit(h, "A1", 500, daily_limit=1000) is True
    assert check_daily_limit(h, "A1", 501, daily_limit=1000) is False


def test_new_amount_alone_exceeds_limit():
    assert check_daily_limit({}, "A1", 50001) is False


def test_zero_new_amount():
    h = {"A1": [txn("withdrawal", 50000)]}
    assert check_daily_limit(h, "A1", 0) is True


def test_zero_limit():
    assert check_daily_limit({}, "A1", 1, daily_limit=0) is False


def test_negative_new_amount_not_validated():
    h = {"A1": [txn("withdrawal", 50100)]}
    assert check_daily_limit(h, "A1", -200) is True


def test_unknown_account_uses_empty_history():
    h = {"A2": [txn("withdrawal", 50000)]}
    assert check_daily_limit(h, "A1", 50000) is True


def test_none_amount_raises():
    with pytest.raises(TypeError):
        check_daily_limit({}, "A1", None)


def test_none_history_raises():
    with pytest.raises(AttributeError):
        check_daily_limit(None, "A1", 100)
