import pytest

from order import place_order


def test_place_order_success_empty_orders():
    orders = {}
    items = [{"product_id": "p1", "qty": 2, "price": 25.0}]

    success, message = place_order(
        orders,
        order_id="ord-1",
        user_id="user-1",
        items=items,
        total_amount=50.0,
        payment_method="card",
        address="123 Main St",
    )

    assert success is True
    assert message == "Order placed"
    assert "ord-1" in orders
    assert orders["ord-1"] == {
        "user_id": "user-1",
        "items": items,
        "total": 50.0,
        "payment_method": "card",
        "address": "123 Main St",
        "status": "placed",
        "cancellation_reason": None,
    }


def test_place_order_preserves_existing_orders():
    existing_order = {
        "user_id": "user-0",
        "items": ["book"],
        "total": 15,
        "payment_method": "cash",
        "address": "10 Elm St",
        "status": "placed",
        "cancellation_reason": None,
    }
    orders = {"ord-0": existing_order}

    success, message = place_order(
        orders,
        order_id="ord-2",
        user_id="user-2",
        items=["pen", "notebook"],
        total_amount=12.5,
        payment_method="paypal",
        address="456 Oak Ave",
    )

    assert success is True
    assert message == "Order placed"
    assert len(orders) == 2
    assert orders["ord-0"] == existing_order
    assert orders["ord-2"]["status"] == "placed"
    assert orders["ord-2"]["cancellation_reason"] is None


def test_place_order_small_positive_amount():
    orders = {}

    success, message = place_order(
        orders,
        order_id=101,
        user_id=42,
        items=["sticker"],
        total_amount=0.01,
        payment_method="wallet",
        address="789 Pine Rd",
    )

    assert success is True
    assert message == "Order placed"
    assert orders[101]["total"] == 0.01


def test_place_order_duplicate_order_id():
    original = {
        "user_id": "user-1",
        "items": ["item-a"],
        "total": 20.0,
        "payment_method": "card",
        "address": "123 Main St",
        "status": "placed",
        "cancellation_reason": None,
    }
    orders = {"ord-1": original.copy()}

    success, message = place_order(
        orders,
        order_id="ord-1",
        user_id="user-2",
        items=["item-b"],
        total_amount=99.0,
        payment_method="cash",
        address="999 Other St",
    )

    assert success is False
    assert message == "Order ID already exists"
    assert orders["ord-1"] == original


@pytest.mark.parametrize("empty_items", [[], (), {}, None])
def test_place_order_empty_or_falsy_items(empty_items):
    orders = {}

    success, message = place_order(
        orders,
        order_id="ord-empty",
        user_id="user-1",
        items=empty_items,
        total_amount=30.0,
        payment_method="card",
        address="123 Main St",
    )

    assert success is False
    assert message == "No items in order"
    assert orders == {}


@pytest.mark.parametrize("invalid_amount", [0, 0.0, -1, -0.01, -100.5])
def test_place_order_non_positive_amount(invalid_amount):
    orders = {}

    success, message = place_order(
        orders,
        order_id="ord-bad-amt",
        user_id="user-1",
        items=["item-1"],
        total_amount=invalid_amount,
        payment_method="card",
        address="123 Main St",
    )

    assert success is False
    assert message == "Invalid order amount"
    assert orders == {}


def test_place_order_validation_precedence_duplicate_id_first():
    orders = {"ord-1": {"status": "placed"}}

    success, message = place_order(
        orders,
        order_id="ord-1",
        user_id="user-1",
        items=[],
        total_amount=-10,
        payment_method="card",
        address="123 Main St",
    )

    assert success is False
    assert message == "Order ID already exists"


def test_place_order_validation_precedence_empty_items_before_amount():
    orders = {}

    success, message = place_order(
        orders,
        order_id="ord-new",
        user_id="user-1",
        items=[],
        total_amount=-10,
        payment_method="card",
        address="123 Main St",
    )

    assert success is False
    assert message == "No items in order"
    assert orders == {}


@pytest.mark.parametrize("bad_amount", [None, "50", "invalid"])
def test_place_order_invalid_amount_type_raises_type_error(bad_amount):
    orders = {}

    with pytest.raises(TypeError):
        place_order(
            orders,
            order_id="ord-type-err",
            user_id="user-1",
            items=["item-1"],
            total_amount=bad_amount,
            payment_method="card",
            address="123 Main St",
        )

    assert orders == {}


def test_place_order_none_orders_raises_type_error():
    with pytest.raises(TypeError):
        place_order(
            None,
            order_id="ord-1",
            user_id="user-1",
            items=["item-1"],
            total_amount=10.0,
            payment_method="card",
            address="123 Main St",
        )
