import pytest
from seller import process_payout


def test_process_payout_normal():
    sellers = {"s1": {"pending_payout": 250.75}}
    ok, msg = process_payout(sellers, "s1")
    assert ok is True
    assert msg == "Payout of 250.75 processed"
    assert sellers["s1"]["pending_payout"] == 0


def test_process_payout_seller_not_found():
    ok, msg = process_payout({}, "missing")
    assert ok is False
    assert msg == "Seller not found"


@pytest.mark.parametrize("amount", [0, -10])
def test_process_payout_non_positive(amount):
    sellers = {"s1": {"pending_payout": amount}}
    ok, msg = process_payout(sellers, "s1")
    assert ok is False
    assert msg == "No pending payout"
    assert sellers["s1"]["pending_payout"] == amount


def test_process_payout_missing_key():
    with pytest.raises(KeyError):
        process_payout({"s1": {}}, "s1")
