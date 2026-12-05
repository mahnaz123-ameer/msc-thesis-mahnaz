import pytest
from promotions import calculate_buy_x_get_y_discount


def test_buy_two_get_one_exact_sets():
    # 6 items, buy 2 get 1 -> 2 free, pay for 4
    assert calculate_buy_x_get_y_discount(6, 100, 2, 1) == 400


def test_partial_set():
    # 5 items -> 1 full set of 3, 1 free, pay for 4
    assert calculate_buy_x_get_y_discount(5, 100, 2, 1) == 400


def test_quantity_below_set_size_no_free_items():
    assert calculate_buy_x_get_y_discount(2, 100, 2, 1) == 200


def test_buy_one_get_one():
    assert calculate_buy_x_get_y_discount(4, 50, 1, 1) == 100


def test_multiple_free_items_per_set():
    # buy 3 get 2: 10 items -> 2 sets, 4 free, pay for 6
    assert calculate_buy_x_get_y_discount(10, 10, 3, 2) == 60


def test_float_price_rounding():
    assert calculate_buy_x_get_y_discount(3, 19.999, 2, 1) == 40.0


def test_single_item():
    assert calculate_buy_x_get_y_discount(1, 99.5, 1, 1) == 99.5


@pytest.mark.parametrize(
    "quantity, price, buy_x, get_y",
    [
        (0, 100, 2, 1),
        (-1, 100, 2, 1),
        (5, 0, 2, 1),
        (5, -10, 2, 1),
        (5, 100, 0, 1),
        (5, 100, 2, 0),
        (5, 100, -2, 1),
        (5, 100, 2, -1),
    ],
)
def test_invalid_inputs_return_none(quantity, price, buy_x, get_y):
    assert calculate_buy_x_get_y_discount(quantity, price, buy_x, get_y) is None


def test_non_numeric_raises():
    with pytest.raises(TypeError):
        calculate_buy_x_get_y_discount("5", 100, 2, 1)
