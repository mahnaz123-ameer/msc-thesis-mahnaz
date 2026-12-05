import pytest
from mobile_banking import mobile_recharge


def test_recharge_success():
    wallets = {"w1": {"balance": 500}}
    success, message = mobile_recharge(wallets, "w1", "01234567890", 100)
    assert success is True
    assert message == "Recharged 100 to 01234567890"
    assert wallets["w1"]["balance"] == 400


def test_recharge_wallet_not_found():
    wallets = {"w1": {"balance": 500}}
    success, message = mobile_recharge(wallets, "w999", "01234567890", 100)
    assert success is False
    assert message == "Wallet not found"


def test_recharge_amount_below_minimum():
    wallets = {"w1": {"balance": 500}}
    success, message = mobile_recharge(wallets, "w1", "01234567890", 9)
    assert success is False
    assert message == "Minimum recharge amount is 10"
    assert wallets["w1"]["balance"] == 500


def test_recharge_amount_minimum_boundary():
    wallets = {"w1": {"balance": 500}}
    success, message = mobile_recharge(wallets, "w1", "01234567890", 10)
    assert success is True
    assert message == "Recharged 10 to 01234567890"
    assert wallets["w1"]["balance"] == 490


def test_recharge_amount_above_maximum():
    wallets = {"w1": {"balance": 2000}}
    success, message = mobile_recharge(wallets, "w1", "01234567890", 1001)
    assert success is False
    assert message == "Maximum recharge amount is 1000"
    assert wallets["w1"]["balance"] == 2000


def test_recharge_amount_maximum_boundary():
    wallets = {"w1": {"balance": 2000}}
    success, message = mobile_recharge(wallets, "w1", "01234567890", 1000)
    assert success is True
    assert message == "Recharged 1000 to 01234567890"
    assert wallets["w1"]["balance"] == 1000


def test_recharge_insufficient_balance():
    wallets = {"w1": {"balance": 50}}
    success, message = mobile_recharge(wallets, "w1", "01234567890", 100)
    assert success is False
    assert message == "Insufficient balance"
    assert wallets["w1"]["balance"] == 50


def test_recharge_invalid_phone_number_too_short():
    wallets = {"w1": {"balance": 500}}
    success, message = mobile_recharge(wallets, "w1", "123456789", 100)
    assert success is False
    assert message == "Invalid phone number"
    assert wallets["w1"]["balance"] == 500


def test_recharge_invalid_phone_number_too_long():
    wallets = {"w1": {"balance": 500}}
    success, message = mobile_recharge(wallets, "w1", "012345678901", 100)
    assert success is False
    assert message == "Invalid phone number"
    assert wallets["w1"]["balance"] == 500


def test_recharge_phone_number_as_integer():
    wallets = {"w1": {"balance": 500}}
    # An integer of 11 digits
    success, message = mobile_recharge(wallets, "w1", 12345678901, 100)
    assert success is True
    assert message == "Recharged 100 to 12345678901"
    assert wallets["w1"]["balance"] == 400
