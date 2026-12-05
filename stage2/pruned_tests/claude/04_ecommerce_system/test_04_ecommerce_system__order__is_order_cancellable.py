import pytest
from order import is_order_cancellable


@pytest.mark.parametrize("status", ["pending", "confirmed", "processing"])
def test_cancellable_statuses(status):
    assert is_order_cancellable({"o1": {"status": status}}, "o1") is True


@pytest.mark.parametrize("status", ["shipped", "delivered", "cancelled"])
def test_non_cancellable_statuses(status):
    assert is_order_cancellable({"o1": {"status": status}}, "o1") is False


def test_missing_order_not_cancellable():
    assert is_order_cancellable({"o1": {"status": "pending"}}, "o2") is False


def test_empty_orders_not_cancellable():
    assert is_order_cancellable({}, "o1") is False


def test_status_case_sensitive():
    assert is_order_cancellable({"o1": {"status": "Shipped"}}, "o1") is True


def test_empty_status_is_cancellable():
    assert is_order_cancellable({"o1": {"status": ""}}, "o1") is True


def test_missing_status_raises():
    with pytest.raises(KeyError):
        is_order_cancellable({"o1": {}}, "o1")


def test_none_orders_raises():
    with pytest.raises(TypeError):
        is_order_cancellable(None, "o1")
