import pytest
from product import update_stock


def test_update_stock_add_positive_quantity():
    products = {"p1": {"name": "Keyboard", "stock": 10}}
    success, message = update_stock(products, "p1", 5)
    assert success is True
    assert message == "Stock updated to 15"
    assert products["p1"]["stock"] == 15
    assert products["p1"]["name"] == "Keyboard"


def test_update_stock_subtract_valid_quantity():
    products = {"p1": {"stock": 10}}
    success, message = update_stock(products, "p1", -4)
    assert success is True
    assert message == "Stock updated to 6"
    assert products["p1"]["stock"] == 6


def test_update_stock_zero_change():
    products = {"p1": {"stock": 10}}
    success, message = update_stock(products, "p1", 0)
    assert success is True
    assert message == "Stock updated to 10"
    assert products["p1"]["stock"] == 10


def test_update_stock_exact_depletion_to_zero():
    products = {"p1": {"stock": 7}}
    success, message = update_stock(products, "p1", -7)
    assert success is True
    assert message == "Stock updated to 0"
    assert products["p1"]["stock"] == 0


def test_update_stock_from_zero_initial_stock():
    products = {"p1": {"stock": 0}}
    success, message = update_stock(products, "p1", 3)
    assert success is True
    assert message == "Stock updated to 3"
    assert products["p1"]["stock"] == 3


def test_update_stock_does_not_affect_other_products():
    products = {
        "p1": {"stock": 10},
        "p2": {"stock": 25},
    }
    success, message = update_stock(products, "p1", -3)
    assert success is True
    assert message == "Stock updated to 7"
    assert products["p1"]["stock"] == 7
    assert products["p2"]["stock"] == 25


def test_update_stock_multiple_consecutive_updates():
    products = {"p1": {"stock": 5}}
    assert update_stock(products, "p1", 10) == (True, "Stock updated to 15")
    assert update_stock(products, "p1", -8) == (True, "Stock updated to 7")
    assert update_stock(products, "p1", -7) == (True, "Stock updated to 0")
    assert products["p1"]["stock"] == 0


def test_update_stock_large_quantity():
    products = {"p1": {"stock": 1}}
    success, message = update_stock(products, "p1", 10**9)
    assert success is True
    assert message == f"Stock updated to {1 + 10**9}"
    assert products["p1"]["stock"] == 1 + 10**9


def test_update_stock_integer_product_id():
    products = {101: {"stock": 4}}
    success, message = update_stock(products, 101, 2)
    assert success is True
    assert message == "Stock updated to 6"
    assert products[101]["stock"] == 6


def test_update_stock_insufficient_stock_does_not_mutate():
    products = {"p1": {"stock": 5}}
    success, message = update_stock(products, "p1", -6)
    assert success is False
    assert message == "Insufficient stock"
    assert products["p1"]["stock"] == 5


def test_update_stock_subtract_from_zero_stock():
    products = {"p1": {"stock": 0}}
    success, message = update_stock(products, "p1", -1)
    assert success is False
    assert message == "Insufficient stock"
    assert products["p1"]["stock"] == 0


def test_update_stock_product_not_found():
    products = {"p1": {"stock": 10}}
    success, message = update_stock(products, "missing", 5)
    assert success is False
    assert message == "Product not found"
    assert products == {"p1": {"stock": 10}}


def test_update_stock_empty_products_dict():
    products = {}
    success, message = update_stock(products, "p1", 5)
    assert success is False
    assert message == "Product not found"
    assert products == {}


def test_update_stock_none_or_empty_product_id_not_present():
    products = {"p1": {"stock": 10}}
    assert update_stock(products, None, 1) == (False, "Product not found")
    assert update_stock(products, "", 1) == (False, "Product not found")


def test_update_stock_none_products_raises_type_error():
    with pytest.raises(TypeError):
        update_stock(None, "p1", 5)


def test_update_stock_missing_stock_key_raises_key_error():
    products = {"p1": {"name": "Mouse"}}
    with pytest.raises(KeyError):
        update_stock(products, "p1", 1)


def test_update_stock_non_subscriptable_product_entry_raises_type_error():
    products = {"p1": None}
    with pytest.raises(TypeError):
        update_stock(products, "p1", 1)


@pytest.mark.parametrize("bad_change", [None, "5", [1], {}])
def test_update_stock_invalid_quantity_change_type_raises_type_error(bad_change):
    products = {"p1": {"stock": 10}}
    with pytest.raises(TypeError):
        update_stock(products, "p1", bad_change)


def test_update_stock_invalid_existing_stock_type_raises_type_error():
    products = {"p1": {"stock": "10"}}
    with pytest.raises(TypeError):
        update_stock(products, "p1", 5)
