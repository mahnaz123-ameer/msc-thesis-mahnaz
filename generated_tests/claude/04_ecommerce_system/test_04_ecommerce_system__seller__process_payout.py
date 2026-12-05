import pytest
from seller import process_payout


def test_payout_processed():
    sellers = {"s1": {"pending_payout": 1500}}
    assert process_payout(sellers, "s1") == (True, "Payout of 1500 processed")
    assert sellers["s1"]["pending_payout"] == 0


def test_float_payout_message():
    sellers = {"s1": {"pending_payout": 99.5}}
    assert process_payout(sellers, "s1") == (True, "Payout of 99.5 processed")


def test_second_payout_has_nothing():
    sellers = {"s1": {"pending_payout": 10}}
    process_payout(sellers, "s1")
    assert process_payout(sellers, "s1") == (False, "No pending payout")


def test_seller_not_found():
    assert process_payout({}, "s1") == (False, "Seller not found")


def test_zero_pending():
    assert process_payout({"s1": {"pending_payout": 0}}, "s1") == (False, "No pending payout")


def test_negative_pending_unchanged():
    sellers = {"s1": {"pending_payout": -20}}
    assert process_payout(sellers, "s1") == (False, "No pending payout")
    assert sellers["s1"]["pending_payout"] == -20


def test_other_sellers_untouched():
    sellers = {"s1": {"pending_payout": 10}, "s2": {"pending_payout": 20}}
    process_payout(sellers, "s1")
    assert sellers["s2"]["pending_payout"] == 20


def test_missing_pending_key_raises():
    with pytest.raises(KeyError):
        process_payout({"s1": {}}, "s1")
