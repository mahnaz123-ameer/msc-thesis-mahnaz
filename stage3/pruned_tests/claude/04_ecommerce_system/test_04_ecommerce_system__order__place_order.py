import pytest
from order import place_order


def test_place_valid_order():
    orders = {}
    items = {"p1": {"quantity": 2}}
    result = place_order(orders, "o1", "u1", items, 500, "bkash", "Dhaka")
    assert result == (True, "Order placed")
    assert orders["o1"] == {
        "user_id": "u1",
        "items": items,
        "total": 500,
        "payment_method": "bkash",
        "address": "Dhaka",
        "status": "placed",
        "cancellation_reason": None,
    }


def test_place_multiple_orders():
    orders = {}
    place_order(orders, "o1", "u1", {"p1": {}}, 10, "card", "A")
    place_order(orders, "o2", "u2", {"p2": {}}, 20, "cod", "B")
    assert set(orders) == {"o1", "o2"}


def test_items_as_list_accepted():
    orders = {}
    assert place_order(orders, "o1", "u1", ["p1"], 1, "card", "A")[0] is True


def test_small_positive_amount():
    orders = {}
    assert place_order(orders, "o1", "u1", {"p1": {}}, 0.01, "card", "A") == (True, "Order placed")


def test_duplicate_order_id():
    orders = {"o1": {"status": "placed"}}
    assert place_order(orders, "o1", "u1", {"p1": {}}, 10, "card", "A") == (False, "Order ID already exists")
    assert orders["o1"] == {"status": "placed"}


def test_empty_items_dict():
    orders = {}
    assert place_order(orders, "o1", "u1", {}, 10, "card", "A") == (False, "No items in order")
    assert orders == {}


def test_empty_items_list():
    assert place_order({}, "o1", "u1", [], 10, "card", "A") == (False, "No items in order")


def test_none_items():
    assert place_order({}, "o1", "u1", None, 10, "card", "A") == (False, "No items in order")


def test_zero_amount():
    orders = {}
    assert place_order(orders, "o1", "u1", {"p1": {}}, 0, "card", "A") == (False, "Invalid order amount")
    assert orders == {}


def test_negative_amount():
    assert place_order({}, "o1", "u1", {"p1": {}}, -5, "card", "A") == (False, "Invalid order amount")


def test_duplicate_checked_before_items():
    orders = {"o1": {}}
    assert place_order(orders, "o1", "u1", {}, 0, "card", "A") == (False, "Order ID already exists")


def test_items_checked_before_amount():
    assert place_order({}, "o1", "u1", {}, -1, "card", "A") == (False, "No items in order")


def test_non_numeric_amount_raises():
    with pytest.raises(TypeError):
        place_order({}, "o1", "u1", {"p1": {}}, "100", "card", "A")
