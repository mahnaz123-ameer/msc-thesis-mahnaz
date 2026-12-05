import pytest
from product import get_products_by_category


def test_returns_matching_active_products():
    products = {
        "p1": {"name": "Laptop", "category": "electronics", "active": True},
        "p2": {"name": "Mouse", "category": "electronics", "active": True},
        "p3": {"name": "Desk", "category": "furniture", "active": True},
    }

    result = get_products_by_category(products, "electronics")

    assert result == {
        "p1": {"name": "Laptop", "category": "electronics", "active": True},
        "p2": {"name": "Mouse", "category": "electronics", "active": True},
    }


def test_excludes_inactive_products_in_matching_category():
    products = {
        "p1": {"name": "Laptop", "category": "electronics", "active": True},
        "p2": {"name": "Tablet", "category": "electronics", "active": False},
    }

    result = get_products_by_category(products, "electronics")

    assert result == {
        "p1": {"name": "Laptop", "category": "electronics", "active": True},
    }


def test_category_matching_is_case_insensitive():
    products = {
        "p1": {"name": "Novel", "category": "Books", "active": True},
        "p2": {"name": "Comic", "category": "BOOKS", "active": True},
        "p3": {"name": "Guide", "category": "books", "active": True},
    }

    result = get_products_by_category(products, "bOoKs")

    assert list(result.keys()) == ["p1", "p2", "p3"]


def test_does_not_mutate_input_products():
    products = {
        "p1": {"name": "Laptop", "category": "electronics", "active": True},
        "p2": {"name": "Desk", "category": "furniture", "active": False},
    }
    original = {k: v.copy() for k, v in products.items()}

    get_products_by_category(products, "electronics")

    assert products == original


def test_empty_products_returns_empty_dict():
    assert get_products_by_category({}, "electronics") == {}


def test_no_matching_category_returns_empty_dict():
    products = {
        "p1": {"name": "Desk", "category": "furniture", "active": True},
    }

    assert get_products_by_category(products, "electronics") == {}


def test_all_matching_products_inactive_returns_empty_dict():
    products = {
        "p1": {"name": "Laptop", "category": "electronics", "active": False},
        "p2": {"name": "Mouse", "category": "electronics", "active": False},
    }

    assert get_products_by_category(products, "electronics") == {}


def test_empty_string_category():
    products = {
        "p1": {"name": "Uncategorized", "category": "", "active": True},
        "p2": {"name": "Laptop", "category": "electronics", "active": True},
    }

    result = get_products_by_category(products, "")

    assert result == {
        "p1": {"name": "Uncategorized", "category": "", "active": True},
    }


def test_whitespace_is_not_stripped_from_category():
    products = {
        "p1": {"name": "Novel", "category": "books", "active": True},
    }

    assert get_products_by_category(products, " books ") == {}


def test_unicode_category_case_insensitive():
    products = {
        "p1": {"name": "Espresso", "category": "Café", "active": True},
    }

    result = get_products_by_category(products, "café")

    assert result == {
        "p1": {"name": "Espresso", "category": "Café", "active": True},
    }


def test_truthy_and_falsy_active_values():
    products = {
        "p1": {"name": "Item 1", "category": "misc", "active": 1},
        "p2": {"name": "Item 2", "category": "misc", "active": 0},
        "p3": {"name": "Item 3", "category": "misc", "active": None},
    }

    result = get_products_by_category(products, "misc")

    assert result == {
        "p1": {"name": "Item 1", "category": "misc", "active": 1},
    }


def test_invalid_products_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_products_by_category(None, "electronics")


def test_invalid_products_list_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_products_by_category([], "electronics")


def test_invalid_category_none_with_non_empty_products_raises_attribute_error():
    products = {
        "p1": {"name": "Laptop", "category": "electronics", "active": True},
    }

    with pytest.raises(AttributeError):
        get_products_by_category(products, None)


def test_invalid_category_int_with_non_empty_products_raises_attribute_error():
    products = {
        "p1": {"name": "Laptop", "category": "electronics", "active": True},
    }

    with pytest.raises(AttributeError):
        get_products_by_category(products, 123)


def test_missing_category_key_raises_key_error():
    products = {
        "p1": {"name": "Laptop", "active": True},
    }

    with pytest.raises(KeyError):
        get_products_by_category(products, "electronics")


def test_missing_active_key_on_matching_category_raises_key_error():
    products = {
        "p1": {"name": "Laptop", "category": "electronics"},
    }

    with pytest.raises(KeyError):
        get_products_by_category(products, "electronics")


def test_non_string_product_category_raises_attribute_error():
    products = {
        "p1": {"name": "Laptop", "category": None, "active": True},
    }

    with pytest.raises(AttributeError):
        get_products_by_category(products, "electronics")


def test_non_subscriptable_product_entry_raises_type_error():
    products = {
        "p1": None,
    }

    with pytest.raises(TypeError):
        get_products_by_category(products, "electronics")
