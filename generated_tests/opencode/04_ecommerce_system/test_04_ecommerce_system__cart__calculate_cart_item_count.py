import copy

import pytest

from cart import calculate_cart_item_count

import cart


def make_items(quantities):
    """Build a cart-items mapping from a sequence of quantities."""
    return {
        f"product_{index}": {"quantity": quantity}
        for index, quantity in enumerate(quantities)
    }


def install_get_cart_items(monkeypatch, items):
    """Replace cart.get_cart_items and record how it is called."""
    calls = []

    def fake_get_cart_items(carts, user_id):
        calls.append((carts, user_id))
        return items

    monkeypatch.setattr(cart, "get_cart_items", fake_get_cart_items, raising=False)
    return calls


def test_sums_quantities_of_all_items(monkeypatch):
    items = make_items([1, 2, 3, 4])
    install_get_cart_items(monkeypatch, items)

    assert calculate_cart_item_count({"user_1": items}, "user_1") == 10


def test_single_item_returns_its_quantity(monkeypatch):
    items = make_items([7])
    install_get_cart_items(monkeypatch, items)

    assert calculate_cart_item_count({"user_1": items}, "user_1") == 7


def test_empty_cart_returns_zero(monkeypatch):
    install_get_cart_items(monkeypatch, {})

    assert calculate_cart_item_count({}, "user_1") == 0


def test_items_with_zero_quantity_do_not_contribute(monkeypatch):
    items = make_items([0, 5, 0, 2])
    install_get_cart_items(monkeypatch, items)

    assert calculate_cart_item_count({"user_1": items}, "user_1") == 7


def test_large_quantities_are_summed(monkeypatch):
    items = make_items([10**6, 2 * 10**6, 3 * 10**6])
    install_get_cart_items(monkeypatch, items)

    assert calculate_cart_item_count({"user_1": items}, "user_1") == 6 * 10**6


def test_uses_item_values_not_item_keys(monkeypatch):
    items = {
        "10": {"quantity": 2},
        "20": {"quantity": 3},
        "30": {"quantity": 4},
    }
    install_get_cart_items(monkeypatch, items)

    assert calculate_cart_item_count({"user_1": items}, "user_1") == 9


def test_passes_carts_and_user_id_to_get_cart_items(monkeypatch):
    carts = {"user_1": make_items([1, 2])}
    calls = install_get_cart_items(monkeypatch, make_items([1, 2]))

    calculate_cart_item_count(carts, "user_1")

    assert len(calls) == 1
    called_carts, called_user_id = calls[0]
    assert called_carts is carts
    assert called_user_id == "user_1"


def test_calls_get_cart_items_exactly_once(monkeypatch):
    calls = install_get_cart_items(monkeypatch, make_items([1, 2, 3]))

    calculate_cart_item_count({"user_1": make_items([1, 2, 3])}, "user_1")

    assert len(calls) == 1


def test_does_not_mutate_the_items_mapping(monkeypatch):
    items = make_items([1, 2, 3])
    snapshot = copy.deepcopy(items)
    install_get_cart_items(monkeypatch, items)

    calculate_cart_item_count({"user_1": items}, "user_1")

    assert items == snapshot


def test_accepts_carts_none_when_get_cart_items_handles_it(monkeypatch):
    calls = install_get_cart_items(monkeypatch, {})

    assert calculate_cart_item_count(None, "user_1") == 0
    assert calls[0] == (None, "user_1")


def test_missing_quantity_key_raises_key_error(monkeypatch):
    items = {"product_1": {"price": 10}}
    install_get_cart_items(monkeypatch, items)

    with pytest.raises(KeyError):
        calculate_cart_item_count({"user_1": items}, "user_1")


def test_non_numeric_quantity_raises_type_error(monkeypatch):
    items = {"product_1": {"quantity": "2"}}
    install_get_cart_items(monkeypatch, items)

    with pytest.raises(TypeError):
        calculate_cart_item_count({"user_1": items}, "user_1")


def test_error_from_get_cart_items_propagates(monkeypatch):
    error = ValueError("unknown user")

    def fake_get_cart_items(carts, user_id):
        raise error

    monkeypatch.setattr(cart, "get_cart_items", fake_get_cart_items, raising=False)

    with pytest.raises(ValueError, match="unknown user"):
        calculate_cart_item_count({}, "missing_user")
