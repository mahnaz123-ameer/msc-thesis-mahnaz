import pytest
from inventory import get_total_reserved


def test_total_reserved_multiple_orders():
    assert get_total_reserved({"p1": {"o1": 3, "o2": 2}}, "p1") == 5


def test_total_reserved_single_order():
    assert get_total_reserved({"p1": {"o1": 7}}, "p1") == 7


def test_total_reserved_unknown_product():
    assert get_total_reserved({"p1": {"o1": 3}}, "p2") == 0


def test_total_reserved_empty_reservations():
    assert get_total_reserved({}, "p1") == 0


def test_total_reserved_product_with_no_orders():
    assert get_total_reserved({"p1": {}}, "p1") == 0


def test_total_reserved_zero_quantities():
    assert get_total_reserved({"p1": {"o1": 0, "o2": 0}}, "p1") == 0


def test_total_reserved_other_products_ignored():
    reservations = {"p1": {"o1": 1}, "p2": {"o2": 100}}
    assert get_total_reserved(reservations, "p1") == 1


def test_total_reserved_none_reservations_raises():
    with pytest.raises(TypeError):
        get_total_reserved(None, "p1")


def test_total_reserved_non_numeric_quantity_raises():
    with pytest.raises(TypeError):
        get_total_reserved({"p1": {"o1": "3"}}, "p1")


def test_total_reserved_product_entry_not_dict_raises():
    with pytest.raises(AttributeError):
        get_total_reserved({"p1": 5}, "p1")
