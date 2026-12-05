import pytest
from product import search_products


def test_search_products_exact_match():
    products = {
        "p1": {"name": "Laptop", "active": True, "price": 999.99},
        "p2": {"name": "Mouse", "active": True, "price": 25.00},
    }
    result = search_products(products, "Laptop")
    assert result == {"p1": {"name": "Laptop", "active": True, "price": 999.99}}


def test_search_products_partial_match():
    products = {
        "p1": {"name": "Wireless Mouse", "active": True},
        "p2": {"name": "Mechanical Keyboard", "active": True},
    }
    result = search_products(products, "mouse")
    assert result == {"p1": {"name": "Wireless Mouse", "active": True}}


def test_search_products_case_insensitive():
    products = {
        "p1": {"name": "Gaming Keyboard", "active": True},
    }
    assert search_products(products, "GAMING") == products
    assert search_products(products, "kEyBoArD") == products


def test_search_products_multiple_matches():
    products = {
        "p1": {"name": "Red Shirt", "active": True},
        "p2": {"name": "Blue Shirt", "active": True},
        "p3": {"name": "Green Hat", "active": True},
    }
    result = search_products(products, "shirt")
    assert result == {
        "p1": {"name": "Red Shirt", "active": True},
        "p2": {"name": "Blue Shirt", "active": True},
    }


def test_search_products_excludes_inactive():
    products = {
        "p1": {"name": "Active Phone", "active": True},
        "p2": {"name": "Discontinued Phone", "active": False},
    }
    result = search_products(products, "phone")
    assert result == {"p1": {"name": "Active Phone", "active": True}}


def test_search_products_no_matches():
    products = {
        "p1": {"name": "Laptop", "active": True},
        "p2": {"name": "Tablet", "active": True},
    }
    assert search_products(products, "camera") == {}


def test_search_products_does_not_mutate_input():
    products = {
        "p1": {"name": "Laptop", "active": True},
        "p2": {"name": "Desk", "active": False},
    }
    snapshot = {k: dict(v) for k, v in products.items()}
    result = search_products(products, "laptop")
    assert result is not products
    assert products == snapshot


def test_search_products_empty_catalog():
    assert search_products({}, "laptop") == {}


def test_search_products_empty_keyword_returns_all_active():
    products = {
        "p1": {"name": "Laptop", "active": True},
        "p2": {"name": "Mouse", "active": False},
        "p3": {"name": "Monitor", "active": True},
    }
    result = search_products(products, "")
    assert result == {
        "p1": {"name": "Laptop", "active": True},
        "p3": {"name": "Monitor", "active": True},
    }


def test_search_products_whitespace_keyword():
    products = {
        "p1": {"name": "USB Cable", "active": True},
        "p2": {"name": "Monitor", "active": True},
    }
    assert search_products(products, " ") == {"p1": {"name": "USB Cable", "active": True}}


def test_search_products_unicode_characters():
    products = {
        "p1": {"name": "Café Mug", "active": True},
        "p2": {"name": "Tea Cup", "active": True},
    }
    assert search_products(products, "CAFÉ") == {"p1": {"name": "Café Mug", "active": True}}


def test_search_products_special_characters_in_name():
    products = {
        "p1": {"name": "C++ Guide (2nd Ed.)", "active": True},
        "p2": {"name": "Python Guide", "active": True},
    }
    assert search_products(products, "c++") == {
        "p1": {"name": "C++ Guide (2nd Ed.)", "active": True}
    }


def test_search_products_truthy_and_falsy_active_values():
    products = {
        "p1": {"name": "Item One", "active": 1},
        "p2": {"name": "Item Two", "active": 0},
        "p3": {"name": "Item Three", "active": None},
    }
    assert search_products(products, "item") == {
        "p1": {"name": "Item One", "active": 1},
    }


def test_search_products_non_string_product_ids():
    products = {
        101: {"name": "Desk", "active": True},
        102: {"name": "Chair", "active": True},
    }
    assert search_products(products, "desk") == {101: {"name": "Desk", "active": True}}


def test_search_products_short_circuits_missing_active_when_name_not_matched():
    products = {
        "p1": {"name": "Chair"},
    }
    assert search_products(products, "desk") == {}


def test_search_products_none_products_raises_attribute_error():
    with pytest.raises(AttributeError):
        search_products(None, "laptop")


def test_search_products_non_dict_products_raises_attribute_error():
    products = [{"name": "Laptop", "active": True}]
    with pytest.raises(AttributeError):
        search_products(products, "laptop")


def test_search_products_none_keyword_raises_attribute_error():
    products = {"p1": {"name": "Laptop", "active": True}}
    with pytest.raises(AttributeError):
        search_products(products, None)


def test_search_products_non_string_keyword_raises_attribute_error():
    products = {"p1": {"name": "Laptop", "active": True}}
    with pytest.raises(AttributeError):
        search_products(products, 123)


def test_search_products_missing_name_key_raises_key_error():
    products = {"p1": {"active": True}}
    with pytest.raises(KeyError):
        search_products(products, "laptop")


def test_search_products_missing_active_key_on_match_raises_key_error():
    products = {"p1": {"name": "Laptop"}}
    with pytest.raises(KeyError):
        search_products(products, "laptop")


def test_search_products_non_string_name_raises_attribute_error():
    products = {"p1": {"name": None, "active": True}}
    with pytest.raises(AttributeError):
        search_products(products, "laptop")


def test_search_products_non_subscriptable_product_entry_raises_type_error():
    products = {"p1": "invalid_entry"}
    with pytest.raises(TypeError):
        search_products(products, "laptop")
