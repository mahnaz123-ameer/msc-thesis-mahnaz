import pytest
from inventory import get_available_stock


def make_inventory():
    return {"p1": {"w1": 10, "w2": 5}, "p2": {"w1": 2}}


def test_available_stock_with_reservations():
    reservations = {"p1": {"o1": 3, "o2": 2}}
    assert get_available_stock(make_inventory(), reservations, "p1") == 10


def test_available_stock_no_reservations():
    assert get_available_stock(make_inventory(), {}, "p1") == 15


def test_available_stock_fully_reserved():
    reservations = {"p1": {"o1": 15}}
    assert get_available_stock(make_inventory(), reservations, "p1") == 0


def test_available_stock_over_reserved_clamped_to_zero():
    reservations = {"p2": {"o1": 5}}
    assert get_available_stock(make_inventory(), reservations, "p2") == 0


def test_available_stock_unknown_product():
    assert get_available_stock(make_inventory(), {}, "p999") == 0


def test_available_stock_reservation_for_other_product_ignored():
    reservations = {"p2": {"o1": 1}}
    assert get_available_stock(make_inventory(), reservations, "p1") == 15


def test_available_stock_empty_reservation_dict_for_product():
    assert get_available_stock(make_inventory(), {"p1": {}}, "p1") == 15


def test_available_stock_none_inventory_raises():
    with pytest.raises(TypeError):
        get_available_stock(None, {}, "p1")


def test_available_stock_none_reservations_raises():
    with pytest.raises(TypeError):
        get_available_stock(make_inventory(), None, "p1")


def test_available_stock_non_numeric_reservation_raises():
    with pytest.raises(TypeError):
        get_available_stock(make_inventory(), {"p1": {"o1": "3"}}, "p1")
