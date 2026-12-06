import pytest
from order import calculate_order_item_count


def test_single_item_with_quantity():
    order = {"items": {"sku_1": {"name": "Book", "quantity": 3}}}
    assert calculate_order_item_count(order) == 3


def test_multiple_items_with_quantities():
    order = {
        "order_id": "ORD-100",
        "items": {
            "sku_1": {"quantity": 2, "price": 10.0},
            "sku_2": {"quantity": 5, "price": 4.5},
            "sku_3": {"quantity": 1, "price": 20.0},
        },
    }
    assert calculate_order_item_count(order) == 8


def test_item_missing_quantity_defaults_to_one():
    order = {"items": {"sku_1": {"name": "Pen"}}}
    assert calculate_order_item_count(order) == 1


def test_mixed_items_with_and_without_quantity():
    order = {
        "items": {
            "sku_1": {"quantity": 4},
            "sku_2": {"name": "Notebook"},
            "sku_3": {"quantity": 2},
        }
    }
    assert calculate_order_item_count(order) == 7


def test_empty_items_dict_returns_zero():
    order = {"items": {}}
    assert calculate_order_item_count(order) == 0


def test_empty_order_dict_returns_zero():
    assert calculate_order_item_count({}) == 0


def test_none_order_returns_zero():
    assert calculate_order_item_count(None) == 0


@pytest.mark.parametrize("falsy_order", [False, 0, "", []])
def test_falsy_order_returns_zero(falsy_order):
    assert calculate_order_item_count(falsy_order) == 0


def test_order_missing_items_key_returns_zero():
    order = {"order_id": "ORD-101", "status": "pending"}
    assert calculate_order_item_count(order) == 0


def test_zero_quantity_items():
    order = {
        "items": {
            "sku_1": {"quantity": 0},
            "sku_2": {"quantity": 3},
            "sku_3": {"quantity": 0},
        }
    }
    assert calculate_order_item_count(order) == 3


def test_large_quantities():
    order = {
        "items": {
            "sku_1": {"quantity": 10**6},
            "sku_2": {"quantity": 2 * 10**6},
        }
    }
    assert calculate_order_item_count(order) == 3 * 10**6


def test_negative_quantity_is_summed_directly():
    order = {
        "items": {
            "sku_1": {"quantity": 5},
            "sku_2": {"quantity": -2},
        }
    }
    assert calculate_order_item_count(order) == 3


def test_float_quantity_is_summed_directly():
    order = {
        "items": {
            "sku_1": {"quantity": 1.5},
            "sku_2": {"quantity": 2.5},
        }
    }
    assert calculate_order_item_count(order) == pytest.approx(4.0)


@pytest.mark.parametrize("invalid_items", [None, [], "abc", 42])
def test_invalid_items_container_raises_attribute_error(invalid_items):
    order = {"items": invalid_items}
    with pytest.raises(AttributeError):
        calculate_order_item_count(order)


@pytest.mark.parametrize("invalid_item_entry", [None, 3, "item", ["quantity", 1]])
def test_invalid_item_entry_raises_attribute_error(invalid_item_entry):
    order = {"items": {"sku_1": invalid_item_entry}}
    with pytest.raises(AttributeError):
        calculate_order_item_count(order)


@pytest.mark.parametrize("invalid_quantity", [None, "2", [1], {"count": 1}])
def test_invalid_quantity_value_raises_type_error(invalid_quantity):
    order = {"items": {"sku_1": {"quantity": invalid_quantity}}}
    with pytest.raises(TypeError):
        calculate_order_item_count(order)


def test_truthy_non_iterable_order_raises_type_error():
    with pytest.raises(TypeError):
        calculate_order_item_count(123)


def test_list_containing_items_string_raises_type_error():
    with pytest.raises(TypeError):
        calculate_order_item_count(["items"])
