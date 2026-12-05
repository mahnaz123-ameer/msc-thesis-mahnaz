import pytest
from inventory import reserve_stock


def test_reserve_new_product():
    reservations = {}
    assert reserve_stock(reservations, "p1", "o1", 3) == (True, "Stock reserved")
    assert reservations == {"p1": {"o1": 3}}


def test_reserve_existing_product_new_order():
    reservations = {"p1": {"o1": 3}}
    assert reserve_stock(reservations, "p1", "o2", 2) == (True, "Stock reserved")
    assert reservations == {"p1": {"o1": 3, "o2": 2}}


def test_reserve_same_order_overwrites_quantity():
    reservations = {"p1": {"o1": 3}}
    assert reserve_stock(reservations, "p1", "o1", 7) == (True, "Stock reserved")
    assert reservations["p1"]["o1"] == 7


def test_minimum_positive_quantity():
    reservations = {}
    assert reserve_stock(reservations, "p1", "o1", 1) == (True, "Stock reserved")


def test_fractional_positive_quantity_accepted():
    reservations = {}
    assert reserve_stock(reservations, "p1", "o1", 0.5)[0] is True
    assert reservations["p1"]["o1"] == 0.5


def test_zero_quantity_rejected():
    reservations = {}
    assert reserve_stock(reservations, "p1", "o1", 0) == (False, "Quantity must be positive")
    assert reservations == {}


def test_negative_quantity_rejected():
    reservations = {"p1": {"o1": 2}}
    assert reserve_stock(reservations, "p1", "o2", -5) == (False, "Quantity must be positive")
    assert reservations == {"p1": {"o1": 2}}


def test_other_products_unaffected():
    reservations = {"p2": {"o9": 1}}
    reserve_stock(reservations, "p1", "o1", 4)
    assert reservations["p2"] == {"o9": 1}


def test_non_numeric_quantity_raises():
    with pytest.raises(TypeError):
        reserve_stock({}, "p1", "o1", "3")


def test_none_quantity_raises():
    with pytest.raises(TypeError):
        reserve_stock({}, "p1", "o1", None)
