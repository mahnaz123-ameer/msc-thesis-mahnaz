import pytest
from cart import calculate_savings


def make_carts():
    return {
        "u1": {
            "p1": {"price": 10.0, "quantity": 2},
            "p2": {"price": 20.0, "quantity": 1},
        },
        "u2": {},
    }


def test_savings_single_discounted_item():
    assert calculate_savings(make_carts(), "u1", {"p1": 15.0}) == 10.0


def test_savings_multiple_discounted_items():
    assert calculate_savings(make_carts(), "u1", {"p1": 15.0, "p2": 25.0}) == 15.0


def test_savings_no_original_prices_is_zero():
    assert calculate_savings(make_carts(), "u1", {}) == 0


def test_savings_original_equals_price_is_zero():
    assert calculate_savings(make_carts(), "u1", {"p1": 10.0, "p2": 20.0}) == 0


def test_savings_negative_total_clamped_to_zero():
    assert calculate_savings(make_carts(), "u1", {"p1": 5.0}) == 0


def test_savings_mixed_positive_and_negative():
    # p1 saves (15-10)*2 = 10, p2 loses (15-20)*1 = -5
    assert calculate_savings(make_carts(), "u1", {"p1": 15.0, "p2": 15.0}) == 5.0


def test_savings_empty_cart():
    assert calculate_savings(make_carts(), "u2", {"p1": 100}) == 0


def test_savings_unknown_user():
    assert calculate_savings(make_carts(), "ghost", {"p1": 100}) == 0


def test_savings_ignores_unrelated_original_prices():
    assert calculate_savings(make_carts(), "u1", {"p999": 1000}) == 0


def test_savings_rounded_to_two_decimals():
    carts = {"u1": {"p1": {"price": 0.2, "quantity": 3}}}
    assert calculate_savings(carts, "u1", {"p1": 0.3}) == 0.3


def test_savings_none_original_prices_raises():
    with pytest.raises(AttributeError):
        calculate_savings(make_carts(), "u1", None)


def test_savings_item_missing_price_raises():
    carts = {"u1": {"p1": {"quantity": 1}}}
    with pytest.raises(KeyError):
        calculate_savings(carts, "u1", {"p1": 10})


def test_savings_none_carts_raises():
    with pytest.raises(AttributeError):
        calculate_savings(None, "u1", {})
