import pytest
from product import get_best_selling_products


def test_normal_sorting_and_filtering():
    products = {
        "p1": {"active": True, "sold_count": 50},
        "p2": {"active": False, "sold_count": 200},
        "p3": {"active": True, "sold_count": 120},
        "p4": {"active": True, "sold_count": 30},
    }
    result = get_best_selling_products(products)
    assert result == [("p3", 120), ("p1", 50), ("p4", 30)]


def test_default_top_n_limits_to_ten():
    products = {
        f"p{i}": {"active": True, "sold_count": i * 10}
        for i in range(1, 16)
    }
    result = get_best_selling_products(products)
    assert len(result) == 10
    assert result == [(f"p{i}", i * 10) for i in range(15, 5, -1)]


def test_custom_top_n():
    products = {
        "p1": {"active": True, "sold_count": 10},
        "p2": {"active": True, "sold_count": 40},
        "p3": {"active": True, "sold_count": 25},
        "p4": {"active": True, "sold_count": 60},
    }
    result = get_best_selling_products(products, top_n=2)
    assert result == [("p4", 60), ("p2", 40)]


def test_empty_products():
    assert get_best_selling_products({}) == []


def test_all_inactive_products():
    products = {
        "p1": {"active": False, "sold_count": 100},
        "p2": {"active": False, "sold_count": 50},
    }
    assert get_best_selling_products(products) == []


def test_top_n_zero():
    products = {
        "p1": {"active": True, "sold_count": 10},
        "p2": {"active": True, "sold_count": 20},
    }
    assert get_best_selling_products(products, top_n=0) == []


def test_top_n_greater_than_active_count():
    products = {
        "p1": {"active": True, "sold_count": 5},
        "p2": {"active": False, "sold_count": 100},
    }
    assert get_best_selling_products(products, top_n=5) == [("p1", 5)]


def test_top_n_none_returns_all_active():
    products = {
        f"p{i}": {"active": True, "sold_count": i}
        for i in range(12)
    }
    result = get_best_selling_products(products, top_n=None)
    assert len(result) == 12
    assert result[0] == ("p11", 11)
    assert result[-1] == ("p0", 0)


def test_top_n_negative_slice_behavior():
    products = {
        "p1": {"active": True, "sold_count": 30},
        "p2": {"active": True, "sold_count": 20},
        "p3": {"active": True, "sold_count": 10},
    }
    assert get_best_selling_products(products, top_n=-1) == [
        ("p1", 30),
        ("p2", 20),
    ]


def test_ties_preserve_insertion_order():
    products = {
        "first": {"active": True, "sold_count": 50},
        "second": {"active": True, "sold_count": 50},
        "third": {"active": True, "sold_count": 50},
    }
    result = get_best_selling_products(products)
    assert result == [("first", 50), ("second", 50), ("third", 50)]


def test_zero_negative_and_float_sold_counts():
    products = {
        "zero": {"active": True, "sold_count": 0},
        "neg": {"active": True, "sold_count": -5},
        "flt": {"active": True, "sold_count": 12.5},
        "int": {"active": True, "sold_count": 12},
    }
    result = get_best_selling_products(products)
    assert result == [
        ("flt", 12.5),
        ("int", 12),
        ("zero", 0),
        ("neg", -5),
    ]


def test_inactive_product_without_sold_count_is_ignored():
    products = {
        "inactive": {"active": False},
        "active": {"active": True, "sold_count": 15},
    }
    assert get_best_selling_products(products) == [("active", 15)]


def test_truthy_and_falsy_active_values():
    products = {
        "one": {"active": 1, "sold_count": 10},
        "zero": {"active": 0, "sold_count": 99},
        "none": {"active": None, "sold_count": 50},
        "nonempty": {"active": "yes", "sold_count": 5},
    }
    assert get_best_selling_products(products) == [
        ("one", 10),
        ("nonempty", 5),
    ]


def test_invalid_products_type_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_best_selling_products(None)

    with pytest.raises(AttributeError):
        get_best_selling_products([("p1", {"active": True, "sold_count": 10})])


def test_missing_active_key_raises_key_error():
    products = {"p1": {"sold_count": 10}}
    with pytest.raises(KeyError):
        get_best_selling_products(products)


def test_active_product_missing_sold_count_raises_key_error():
    products = {"p1": {"active": True}}
    with pytest.raises(KeyError):
        get_best_selling_products(products)


def test_non_subscriptable_product_value_raises_type_error():
    products = {"p1": None}
    with pytest.raises(TypeError):
        get_best_selling_products(products)


def test_uncomparable_sold_counts_raises_type_error():
    products = {
        "p1": {"active": True, "sold_count": 10},
        "p2": {"active": True, "sold_count": "20"},
    }
    with pytest.raises(TypeError):
        get_best_selling_products(products)


def test_invalid_top_n_type_raises_type_error():
    products = {"p1": {"active": True, "sold_count": 10}}
    with pytest.raises(TypeError):
        get_best_selling_products(products, top_n="2")

    with pytest.raises(TypeError):
        get_best_selling_products(products, top_n=1.5)
