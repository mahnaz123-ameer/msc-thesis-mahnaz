import pytest
from seller import suspend_seller


def test_suspend_seller_success():
    sellers = {
        "s123": {
            "name": "Acme Corp",
            "active": True,
            "suspension_reason": None,
        }
    }
    success, message = suspend_seller(
        sellers, "s123", "Violation of terms of service"
    )

    assert success is True
    assert message == "Seller suspended"
    assert sellers["s123"]["active"] is False
    assert sellers["s123"]["suspension_reason"] == "Violation of terms of service"


def test_suspend_seller_not_found():
    sellers = {
        "s123": {
            "name": "Acme Corp",
            "active": True,
            "suspension_reason": None,
        }
    }
    success, message = suspend_seller(
        sellers, "non_existent_id", "Fraudulent activity"
    )

    assert success is False
    assert message == "Seller not found"


def test_suspend_seller_already_suspended():
    sellers = {
        "s123": {
            "name": "Acme Corp",
            "active": False,
            "suspension_reason": "Old reason",
        }
    }
    success, message = suspend_seller(
        sellers, "s123", "New reason"
    )

    assert success is True
    assert message == "Seller suspended"
    assert sellers["s123"]["active"] is False
    assert sellers["s123"]["suspension_reason"] == "New reason"


def test_suspend_seller_empty_dict():
    sellers = {}
    success, message = suspend_seller(sellers, "s123", "Reason")

    assert success is False
    assert message == "Seller not found"


def test_suspend_seller_empty_reason():
    sellers = {
        "s123": {
            "name": "Acme Corp",
            "active": True,
            "suspension_reason": None,
        }
    }
    success, message = suspend_seller(sellers, "s123", "")

    assert success is True
    assert message == "Seller suspended"
    assert sellers["s123"]["active"] is False
    assert sellers["s123"]["suspension_reason"] == ""
