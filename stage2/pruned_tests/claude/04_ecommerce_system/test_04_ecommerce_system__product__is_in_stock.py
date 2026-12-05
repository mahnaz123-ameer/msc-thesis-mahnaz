import pytest
from product import is_in_stock


def test_in_stock_positive():
    assert is_in_stock({"p1": {"stock": 5}}, "p1") is True


def test_in_stock_one_unit():
    assert is_in_stock({"p1": {"stock": 1}}, "p1") is True


def test_out_of_stock_zero():
    assert is_in_stock({"p1": {"stock": 0}}, "p1") is False


def test_out_of_stock_negative():
    assert is_in_stock({"p1": {"stock": -3}}, "p1") is False


def test_missing_product():
    assert is_in_stock({"p1": {"stock": 5}}, "p2") is False


def test_empty_catalog():
    assert is_in_stock({}, "p1") is False


def test_fractional_stock():
    assert is_in_stock({"p1": {"stock": 0.5}}, "p1") is True


def test_missing_stock_key_raises():
    with pytest.raises(KeyError):
        is_in_stock({"p1": {"name": "Phone"}}, "p1")


def test_string_stock_raises():
    with pytest.raises(TypeError):
        is_in_stock({"p1": {"stock": "5"}}, "p1")


def test_none_products_raises():
    with pytest.raises(TypeError):
        is_in_stock(None, "p1")
