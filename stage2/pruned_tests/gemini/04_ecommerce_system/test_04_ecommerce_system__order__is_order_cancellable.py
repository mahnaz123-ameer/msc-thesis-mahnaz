from order import is_order_cancellable
import pytest


def test_order_cancellable_status_pending():
    orders = {
        101: {"status": "pending"},
    }
    assert is_order_cancellable(orders, 101) is True


def test_order_cancellable_status_processing():
    orders = {
        102: {"status": "processing"},
    }
    assert is_order_cancellable(orders, 102) is True


def test_order_cancellable_status_shipped():
    orders = {
        103: {"status": "shipped"},
    }
    assert is_order_cancellable(orders, 103) is False


def test_order_cancellable_status_delivered():
    orders = {
        104: {"status": "delivered"},
    }
    assert is_order_cancellable(orders, 104) is False


def test_order_cancellable_status_already_cancelled():
    orders = {
        105: {"status": "cancelled"},
    }
    assert is_order_cancellable(orders, 105) is False


def test_order_not_found():
    orders = {
        101: {"status": "pending"},
    }
    assert is_order_cancellable(orders, 999) is False


def test_empty_orders_dict():
    orders = {}
    assert is_order_cancellable(orders, 101) is False


def test_invalid_order_id_type():
    orders = {
        101: {"status": "pending"},
    }
    # Passing a string when keys are integers
    assert is_order_cancellable(orders, "101") is False
