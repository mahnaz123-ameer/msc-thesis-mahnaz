from promotions import calculate_buy_x_get_y_discount
import json
import pytest



def test_calculate_buy_x_get_y_discount_02_zero_quantity():
    result = calculate_buy_x_get_y_discount(quantity=0, price=250, buy_x=10, get_y_free=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_buy_x_get_y_discount_03_one_quantity():
    result = calculate_buy_x_get_y_discount(quantity=1, price=250, buy_x=10, get_y_free=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '250'


def test_calculate_buy_x_get_y_discount_05_quantity():
    result = calculate_buy_x_get_y_discount(quantity=100, price=250, buy_x=10, get_y_free=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12500'

def test_calculate_buy_x_get_y_discount_06_negative_quantity():
    result = calculate_buy_x_get_y_discount(quantity=-1, price=250, buy_x=10, get_y_free=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'


def test_calculate_buy_x_get_y_discount_08_zero_price():
    result = calculate_buy_x_get_y_discount(quantity=2, price=0, buy_x=10, get_y_free=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_buy_x_get_y_discount_09_one_price():
    result = calculate_buy_x_get_y_discount(quantity=2, price=1, buy_x=10, get_y_free=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2'

