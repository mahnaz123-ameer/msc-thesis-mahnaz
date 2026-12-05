import pytest
from promotions import calculate_buy_x_get_y_discount


def test_buy_x_get_y_exact_set():
    # Buy 2 get 1 free: 3 items at 10 -> 1 free, 2 payable = 20.0
    assert calculate_buy_x_get_y_discount(3, 10.0, 2, 1) == 20.0


def test_buy_x_get_y_multiple_sets_with_remainder():
    # Buy 2 get 1 free: 7 items -> 2 sets (2 free), 5 payable at 5.5 = 27.5
    assert calculate_buy_x_get_y_discount(7, 5.5, 2, 1) == 27.5


def test_buy_x_get_y_fewer_than_set():
    # 2 items < 2+1=3 -> 0 free, 2 payable
    assert calculate_buy_x_get_y_discount(2, 12.345, 2, 1) == 24.69


@pytest.mark.parametrize(
    "quantity,price,buy_x,get_y",
    [
        (0, 10.0, 2, 1),
        (-1, 10.0, 2, 1),
        (3, 0, 2, 1),
        (3, -5.0, 2, 1),
        (3, 10.0, 0, 1),
        (3, 10.0, -2, 1),
        (3, 10.0, 2, 0),
        (3, 10.0, 2, -1),
    ],
)
def test_buy_x_get_y_non_positive_inputs(quantity, price, buy_x, get_y):
    assert calculate_buy_x_get_y_discount(quantity, price, buy_x, get_y) is None


def test_buy_x_get_y_invalid_type():
    with pytest.raises(TypeError):
        calculate_buy_x_get_y_discount("3", 10.0, 2, 1)
