import pytest
from order import has_order_been_delivered


def test_delivered_order():
    assert has_order_been_delivered({"o1": {"status": "delivered"}}, "o1") is True


@pytest.mark.parametrize("status", ["pending", "processing", "shipped", "cancelled"])
def test_non_delivered_statuses(status):
    assert has_order_been_delivered({"o1": {"status": status}}, "o1") is False


def test_missing_order_returns_false():
    assert has_order_been_delivered({"o1": {"status": "delivered"}}, "o2") is False


def test_empty_orders_returns_false():
    assert has_order_been_delivered({}, "o1") is False


def test_status_is_case_sensitive():
    assert has_order_been_delivered({"o1": {"status": "Delivered"}}, "o1") is False


def test_status_with_whitespace_not_delivered():
    assert has_order_been_delivered({"o1": {"status": " delivered "}}, "o1") is False


def test_order_missing_status_raises():
    with pytest.raises(KeyError):
        has_order_been_delivered({"o1": {}}, "o1")


def test_none_orders_raises():
    with pytest.raises(TypeError):
        has_order_been_delivered(None, "o1")
