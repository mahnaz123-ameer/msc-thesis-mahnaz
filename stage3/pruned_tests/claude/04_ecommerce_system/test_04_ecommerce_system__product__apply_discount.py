import pytest
from product import apply_discount


def make(original=1000, price=1000):
    return {"p1": {"original_price": original, "price": price}}


def test_apply_discount():
    products = make()
    assert apply_discount(products, "p1", 15) == (True, "Discount applied. New price: 850.0")
    assert products["p1"]["price"] == 850.0


def test_discount_based_on_original_price_not_current():
    products = make(original=1000, price=500)
    apply_discount(products, "p1", 10)
    assert products["p1"]["price"] == 900.0


def test_repeated_discounts_do_not_stack():
    products = make()
    apply_discount(products, "p1", 10)
    apply_discount(products, "p1", 10)
    assert products["p1"]["price"] == 900.0


def test_zero_discount_resets_to_original():
    products = make(original=1000, price=700)
    assert apply_discount(products, "p1", 0)[0] is True
    assert products["p1"]["price"] == 1000


def test_max_discount_90():
    products = make()
    assert apply_discount(products, "p1", 90)[0] is True
    assert products["p1"]["price"] == 100.0


def test_rounding():
    products = make(original=99.99)
    apply_discount(products, "p1", 33)
    assert products["p1"]["price"] == 66.99


def test_original_price_unchanged():
    products = make()
    apply_discount(products, "p1", 20)
    assert products["p1"]["original_price"] == 1000


def test_product_not_found():
    assert apply_discount({}, "p1", 10) == (False, "Product not found")


def test_negative_discount():
    products = make()
    assert apply_discount(products, "p1", -1) == (False, "Discount must be between 0 and 90%")
    assert products["p1"]["price"] == 1000


def test_discount_above_90():
    products = make()
    assert apply_discount(products, "p1", 90.01) == (False, "Discount must be between 0 and 90%")
    assert products["p1"]["price"] == 1000


def test_non_numeric_discount_raises():
    with pytest.raises(TypeError):
        apply_discount(make(), "p1", "10")
