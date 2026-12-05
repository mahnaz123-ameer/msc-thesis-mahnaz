from unittest.mock import call, patch
import pytest

from cart import merge_carts


def test_merge_carts_single_item_new_user():
    carts = {"guest_1": {"p1": {"quantity": 2, "price": 10.5}}}

    with patch("cart.add_to_cart") as mock_add:
        result = merge_carts(carts, "guest_1", "user_1")

    assert result == (True, "Carts merged")
    assert "guest_1" not in carts
    mock_add.assert_called_once_with(carts, "user_1", "p1", 2, 10.5)


def test_merge_carts_multiple_items_existing_user():
    carts = {
        "guest_1": {
            "p1": {"quantity": 1, "price": 5.0},
            "p2": {"quantity": 3, "price": 12.0},
        },
        "user_1": {
            "p1": {"quantity": 2, "price": 5.0},
            "p3": {"quantity": 1, "price": 20.0},
        },
        "other_user": {
            "p9": {"quantity": 4, "price": 1.5},
        },
    }

    def fake_add(c, uid, pid, qty, price):
        user_cart = c.setdefault(uid, {})
        if pid in user_cart:
            user_cart[pid]["quantity"] += qty
        else:
            user_cart[pid] = {"quantity": qty, "price": price}

    with patch("cart.add_to_cart", side_effect=fake_add) as mock_add:
        result = merge_carts(carts, "guest_1", "user_1")

    assert result == (True, "Carts merged")
    assert "guest_1" not in carts
    assert carts["user_1"] == {
        "p1": {"quantity": 3, "price": 5.0},
        "p2": {"quantity": 3, "price": 12.0},
        "p3": {"quantity": 1, "price": 20.0},
    }
    assert carts["other_user"] == {"p9": {"quantity": 4, "price": 1.5}}
    mock_add.assert_has_calls(
        [
            call(carts, "user_1", "p1", 1, 5.0),
            call(carts, "user_1", "p2", 3, 12.0),
        ],
        any_order=True,
    )
    assert mock_add.call_count == 2


def test_merge_carts_guest_not_in_carts():
    carts = {"user_1": {"p1": {"quantity": 1, "price": 9.99}}}

    with patch("cart.add_to_cart") as mock_add:
        result = merge_carts(carts, "missing_guest", "user_1")

    assert result == (True, "Nothing to merge")
    assert carts == {"user_1": {"p1": {"quantity": 1, "price": 9.99}}}
    mock_add.assert_not_called()


def test_merge_carts_empty_carts_dict():
    carts = {}

    with patch("cart.add_to_cart") as mock_add:
        result = merge_carts(carts, "guest_1", "user_1")

    assert result == (True, "Nothing to merge")
    assert carts == {}
    mock_add.assert_not_called()


def test_merge_carts_empty_guest_cart():
    carts = {"guest_1": {}, "user_1": {"p1": {"quantity": 1, "price": 4.0}}}

    with patch("cart.add_to_cart") as mock_add:
        result = merge_carts(carts, "guest_1", "user_1")

    assert result == (True, "Carts merged")
    assert "guest_1" not in carts
    assert carts == {"user_1": {"p1": {"quantity": 1, "price": 4.0}}}
    mock_add.assert_not_called()


def test_merge_carts_same_guest_and_user_id():
    carts = {"same_id": {"p1": {"quantity": 2, "price": 3.0}}}

    with patch("cart.add_to_cart") as mock_add:
        result = merge_carts(carts, "same_id", "same_id")

    assert result == (True, "Carts merged")
    assert "same_id" not in carts
    mock_add.assert_called_once_with(carts, "same_id", "p1", 2, 3.0)


def test_merge_carts_falsy_guest_id_present():
    carts = {0: {"p1": {"quantity": 0, "price": 0.0}}}

    with patch("cart.add_to_cart") as mock_add:
        result = merge_carts(carts, 0, "")

    assert result == (True, "Carts merged")
    assert 0 not in carts
    mock_add.assert_called_once_with(carts, "", "p1", 0, 0.0)


def test_merge_carts_none_guest_id_absent():
    carts = {"user_1": {}}

    with patch("cart.add_to_cart") as mock_add:
        result = merge_carts(carts, None, "user_1")

    assert result == (True, "Nothing to merge")
    assert carts == {"user_1": {}}
    mock_add.assert_not_called()


def test_merge_carts_invalid_carts_none():
    with pytest.raises(TypeError):
        merge_carts(None, "guest_1", "user_1")


def test_merge_carts_invalid_unhashable_guest_id():
    carts = {"guest_1": {}}

    with pytest.raises(TypeError):
        merge_carts(carts, ["guest_1"], "user_1")


def test_merge_carts_invalid_guest_cart_not_mapping():
    carts = {"guest_1": ["p1"]}

    with pytest.raises(AttributeError):
        merge_carts(carts, "guest_1", "user_1")


def test_merge_carts_invalid_item_missing_quantity():
    carts = {"guest_1": {"p1": {"price": 10.0}}}

    with patch("cart.add_to_cart") as mock_add:
        with pytest.raises(KeyError):
            merge_carts(carts, "guest_1", "user_1")

    assert "guest_1" in carts
    mock_add.assert_not_called()


def test_merge_carts_invalid_item_missing_price():
    carts = {"guest_1": {"p1": {"quantity": 2}}}

    with patch("cart.add_to_cart") as mock_add:
        with pytest.raises(KeyError):
            merge_carts(carts, "guest_1", "user_1")

    assert "guest_1" in carts
    mock_add.assert_not_called()


def test_merge_carts_invalid_item_not_subscriptable():
    carts = {"guest_1": {"p1": None}}

    with patch("cart.add_to_cart") as mock_add:
        with pytest.raises(TypeError):
            merge_carts(carts, "guest_1", "user_1")

    assert "guest_1" in carts
    mock_add.assert_not_called()


def test_merge_carts_add_to_cart_raises_keeps_guest_cart():
    carts = {"guest_1": {"p1": {"quantity": -1, "price": 10.0}}}

    with patch("cart.add_to_cart", side_effect=ValueError("invalid quantity")):
        with pytest.raises(ValueError, match="invalid quantity"):
            merge_carts(carts, "guest_1", "user_1")

    assert "guest_1" in carts
