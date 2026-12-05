import pytest

from product import get_low_stock_products


def test_default_threshold_filters_low_stock_products():
    products = {
        "p1": {"name": "Keyboard", "stock": 5, "price": 49.99},
        "p2": {"name": "Mouse", "stock": 10, "price": 19.99},
        "p3": {"name": "Monitor", "stock": 11, "price": 199.99},
        "p4": {"name": "USB Cable", "stock": 0, "price": 5.99},
    }

    result = get_low_stock_products(products)

    assert result == {
        "p1": {"name": "Keyboard", "stock": 5, "price": 49.99},
        "p2": {"name": "Mouse", "stock": 10, "price": 19.99},
        "p4": {"name": "USB Cable", "stock": 0, "price": 5.99},
    }


def test_custom_threshold_filters_correctly():
    products = {
        1: {"name": "Desk", "stock": 3},
        2: {"name": "Chair", "stock": 5},
        3: {"name": "Lamp", "stock": 6},
    }

    result = get_low_stock_products(products, threshold=5)

    assert result == {
        1: {"name": "Desk", "stock": 3},
        2: {"name": "Chair", "stock": 5},
    }


def test_all_products_below_or_equal_threshold():
    products = {
        "a": {"stock": 1},
        "b": {"stock": 2},
        "c": {"stock": 10},
    }

    result = get_low_stock_products(products)

    assert result == products


def test_no_products_below_or_equal_threshold():
    products = {
        "a": {"stock": 11},
        "b": {"stock": 50},
        "c": {"stock": 100},
    }

    result = get_low_stock_products(products)

    assert result == {}


def test_does_not_mutate_input_dict():
    products = {
        "p1": {"name": "Item 1", "stock": 2},
        "p2": {"name": "Item 2", "stock": 20},
    }
    original_copy = {k: dict(v) for k, v in products.items()}

    result = get_low_stock_products(products, threshold=10)

    assert products == original_copy
    assert result is not products


def test_empty_products_returns_empty_dict():
    assert get_low_stock_products({}) == {}
    assert get_low_stock_products({}, threshold=0) == {}


def test_threshold_boundary_values():
    products = {
        "below": {"stock": 9},
        "equal": {"stock": 10},
        "above": {"stock": 11},
    }

    result = get_low_stock_products(products, threshold=10)

    assert list(result.keys()) == ["below", "equal"]


def test_zero_threshold_and_zero_stock():
    products = {
        "out": {"stock": 0},
        "one": {"stock": 1},
    }

    result = get_low_stock_products(products, threshold=0)

    assert result == {"out": {"stock": 0}}


def test_negative_stock_and_negative_threshold():
    products = {
        "neg_deep": {"stock": -5},
        "neg_equal": {"stock": -2},
        "neg_above": {"stock": -1},
        "zero": {"stock": 0},
    }

    result = get_low_stock_products(products, threshold=-2)

    assert result == {
        "neg_deep": {"stock": -5},
        "neg_equal": {"stock": -2},
    }


def test_float_stock_and_threshold():
    products = {
        "a": {"stock": 4.5},
        "b": {"stock": 5.0},
        "c": {"stock": 5.1},
    }

    result = get_low_stock_products(products, threshold=5.0)

    assert result == {
        "a": {"stock": 4.5},
        "b": {"stock": 5.0},
    }


@pytest.mark.parametrize("invalid_products", [None, [], [("p1", {"stock": 1})], "not a dict", 123])
def test_non_dict_products_raises_attribute_error(invalid_products):
    with pytest.raises(AttributeError):
        get_low_stock_products(invalid_products)


def test_missing_stock_key_raises_key_error():
    products = {
        "p1": {"name": "No Stock Field"},
    }

    with pytest.raises(KeyError):
        get_low_stock_products(products)


@pytest.mark.parametrize("invalid_entry", [None, 5, "invalid"])
def test_non_subscriptable_product_entry_raises_type_error(invalid_entry):
    products = {"p1": invalid_entry}

    with pytest.raises(TypeError):
        get_low_stock_products(products)


@pytest.mark.parametrize("invalid_stock", ["5", None, [1], {"qty": 1}])
def test_non_comparable_stock_value_raises_type_error(invalid_stock):
    products = {"p1": {"stock": invalid_stock}}

    with pytest.raises(TypeError):
        get_low_stock_products(products, threshold=10)


@pytest.mark.parametrize("invalid_threshold", [None, "10", [10]])
def test_non_comparable_threshold_raises_type_error(invalid_threshold):
    products = {"p1": {"stock": 5}}

    with pytest.raises(TypeError):
        get_low_stock_products(products, threshold=invalid_threshold)
