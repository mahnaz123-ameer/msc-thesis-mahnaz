import pytest

from product import calculate_seller_revenue


def test_single_product_for_seller():
    products = {
        "p1": {"seller_id": "s1", "price": 25.0, "sold_count": 4},
    }
    assert calculate_seller_revenue(products, "s1") == 100.0


def test_multiple_products_for_seller():
    products = {
        "p1": {"seller_id": "s1", "price": 10.5, "sold_count": 2},
        "p2": {"seller_id": "s1", "price": 5.25, "sold_count": 4},
    }
    assert calculate_seller_revenue(products, "s1") == 42.0


def test_filters_out_other_sellers():
    products = {
        "p1": {"seller_id": "s1", "price": 15.0, "sold_count": 2},
        "p2": {"seller_id": "s2", "price": 100.0, "sold_count": 10},
        "p3": {"seller_id": "s1", "price": 5.0, "sold_count": 3},
    }
    assert calculate_seller_revenue(products, "s1") == 45.0


def test_integer_seller_id():
    products = {
        1: {"seller_id": 42, "price": 12, "sold_count": 3},
        2: {"seller_id": 99, "price": 50, "sold_count": 1},
    }
    assert calculate_seller_revenue(products, 42) == 36


def test_rounds_to_two_decimal_places():
    products = {
        "p1": {"seller_id": "s1", "price": 0.1, "sold_count": 3},
        "p2": {"seller_id": "s1", "price": 10.126, "sold_count": 1},
    }
    assert calculate_seller_revenue(products, "s1") == 10.43


def test_empty_products_returns_zero():
    assert calculate_seller_revenue({}, "s1") == 0


def test_no_matching_seller_returns_zero():
    products = {
        "p1": {"seller_id": "s2", "price": 20.0, "sold_count": 5},
    }
    assert calculate_seller_revenue(products, "s1") == 0


def test_zero_sold_count_returns_zero():
    products = {
        "p1": {"seller_id": "s1", "price": 99.99, "sold_count": 0},
    }
    assert calculate_seller_revenue(products, "s1") == 0


def test_zero_price_returns_zero():
    products = {
        "p1": {"seller_id": "s1", "price": 0.0, "sold_count": 10},
    }
    assert calculate_seller_revenue(products, "s1") == 0


def test_none_seller_id_matches_none():
    products = {
        "p1": {"seller_id": None, "price": 10.0, "sold_count": 2},
        "p2": {"seller_id": "s1", "price": 30.0, "sold_count": 1},
    }
    assert calculate_seller_revenue(products, None) == 20.0


def test_non_matching_product_missing_price_or_sold_count_is_ignored():
    products = {
        "p1": {"seller_id": "s2"},
        "p2": {"seller_id": "s1", "price": 12.5, "sold_count": 2},
    }
    assert calculate_seller_revenue(products, "s1") == 25.0


def test_large_values():
    products = {
        "p1": {"seller_id": "s1", "price": 1_000_000.99, "sold_count": 1_000},
    }
    assert calculate_seller_revenue(products, "s1") == 1_000_000_990.0


@pytest.mark.parametrize("invalid_products", [None, [], "products", 123])
def test_invalid_products_container_raises_attribute_error(invalid_products):
    with pytest.raises(AttributeError):
        calculate_seller_revenue(invalid_products, "s1")


@pytest.mark.parametrize("invalid_entry", [None, 123, ["s1", 10, 2]])
def test_non_mapping_product_entry_raises_type_error(invalid_entry):
    products = {"p1": invalid_entry}
    with pytest.raises(TypeError):
        calculate_seller_revenue(products, "s1")


def test_missing_seller_id_key_raises_key_error():
    products = {
        "p1": {"price": 10.0, "sold_count": 2},
    }
    with pytest.raises(KeyError):
        calculate_seller_revenue(products, "s1")


def test_missing_price_key_raises_key_error():
    products = {
        "p1": {"seller_id": "s1", "sold_count": 2},
    }
    with pytest.raises(KeyError):
        calculate_seller_revenue(products, "s1")


def test_missing_sold_count_key_raises_key_error():
    products = {
        "p1": {"seller_id": "s1", "price": 10.0},
    }
    with pytest.raises(KeyError):
        calculate_seller_revenue(products, "s1")


@pytest.mark.parametrize(
    "price,sold_count",
    [
        (None, 2),
        (10.0, None),
        ("10.0", "2"),
    ],
)
def test_invalid_price_or_sold_count_type_raises_type_error(price, sold_count):
    products = {
        "p1": {"seller_id": "s1", "price": price, "sold_count": sold_count},
    }
    with pytest.raises(TypeError):
        calculate_seller_revenue(products, "s1")
