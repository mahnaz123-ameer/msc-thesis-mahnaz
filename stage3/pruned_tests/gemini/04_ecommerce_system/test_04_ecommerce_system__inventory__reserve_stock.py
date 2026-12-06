import pytest
from inventory import reserve_stock


def test_reserve_stock_new_product():
    reservations = {}
    success, message = reserve_stock(reservations, "prod-1", "order-1", 5)

    assert success is True
    assert message == "Stock reserved"
    assert reservations == {"prod-1": {"order-1": 5}}


def test_reserve_stock_existing_product_new_order():
    reservations = {"prod-1": {"order-1": 5}}
    success, message = reserve_stock(reservations, "prod-1", "order-2", 3)

    assert success is True
    assert message == "Stock reserved"
    assert reservations == {"prod-1": {"order-1": 5, "order-2": 3}}


def test_reserve_stock_overwrites_existing_order_quantity():
    reservations = {"prod-1": {"order-1": 5}}
    success, message = reserve_stock(reservations, "prod-1", "order-1", 12)

    assert success is True
    assert message == "Stock reserved"
    assert reservations == {"prod-1": {"order-1": 12}}


def test_reserve_stock_multiple_products_isolated():
    reservations = {}
    reserve_stock(reservations, "prod-1", "order-1", 2)
    reserve_stock(reservations, "prod-2", "order-1", 7)

    assert reservations == {
        "prod-1": {"order-1": 2},
        "prod-2": {"order-1": 7},
    }


def test_reserve_stock_mutates_dict_in_place():
    reservations = {}
    original_ref = reservations
    reserve_stock(reservations, "prod-1", "order-1", 1)

    assert reservations is original_ref


def test_reserve_stock_minimum_positive_integer_quantity():
    reservations = {}
    success, message = reserve_stock(reservations, "prod-1", "order-1", 1)

    assert (success, message) == (True, "Stock reserved")
    assert reservations == {"prod-1": {"order-1": 1}}


def test_reserve_stock_large_quantity():
    reservations = {}
    large_qty = 10**9
    success, message = reserve_stock(reservations, "prod-1", "order-1", large_qty)

    assert (success, message) == (True, "Stock reserved")
    assert reservations["prod-1"]["order-1"] == large_qty


def test_reserve_stock_positive_float_quantity():
    reservations = {}
    success, message = reserve_stock(reservations, "prod-1", "order-1", 0.5)

    assert (success, message) == (True, "Stock reserved")
    assert reservations == {"prod-1": {"order-1": 0.5}}


def test_reserve_stock_hashable_non_string_ids():
    reservations = {}
    success, message = reserve_stock(reservations, 101, ("order", 1), 4)

    assert (success, message) == (True, "Stock reserved")
    assert reservations == {101: {("order", 1): 4}}


def test_reserve_stock_zero_quantity_rejected_without_mutation():
    reservations = {}
    success, message = reserve_stock(reservations, "prod-1", "order-1", 0)

    assert success is False
    assert message == "Quantity must be positive"
    assert reservations == {}


def test_reserve_stock_zero_float_quantity_rejected():
    reservations = {}
    success, message = reserve_stock(reservations, "prod-1", "order-1", 0.0)

    assert (success, message) == (False, "Quantity must be positive")
    assert reservations == {}


def test_reserve_stock_negative_quantity_rejected_preserves_existing():
    reservations = {"prod-1": {"order-1": 5}}
    success, message = reserve_stock(reservations, "prod-1", "order-1", -3)

    assert success is False
    assert message == "Quantity must be positive"
    assert reservations == {"prod-1": {"order-1": 5}}


def test_reserve_stock_small_negative_float_rejected():
    reservations = {}
    success, message = reserve_stock(reservations, "prod-1", "order-1", -0.001)

    assert (success, message) == (False, "Quantity must be positive")
    assert reservations == {}


def test_reserve_stock_none_quantity_raises_type_error():
    reservations = {}
    with pytest.raises(TypeError):
        reserve_stock(reservations, "prod-1", "order-1", None)


def test_reserve_stock_string_quantity_raises_type_error():
    reservations = {}
    with pytest.raises(TypeError):
        reserve_stock(reservations, "prod-1", "order-1", "5")


def test_reserve_stock_none_reservations_with_valid_quantity_raises_type_error():
    with pytest.raises(TypeError):
        reserve_stock(None, "prod-1", "order-1", 3)


def test_reserve_stock_none_reservations_with_non_positive_quantity_returns_false():
    success, message = reserve_stock(None, "prod-1", "order-1", 0)

    assert (success, message) == (False, "Quantity must be positive")


def test_reserve_stock_unhashable_product_id_raises_type_error():
    reservations = {}
    with pytest.raises(TypeError):
        reserve_stock(reservations, ["prod-1"], "order-1", 2)


def test_reserve_stock_unhashable_order_id_raises_type_error():
    reservations = {}
    with pytest.raises(TypeError):
        reserve_stock(reservations, "prod-1", ["order-1"], 2)
