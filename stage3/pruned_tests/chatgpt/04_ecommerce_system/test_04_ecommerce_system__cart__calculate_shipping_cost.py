from cart import calculate_shipping_cost
import json
import pytest


def test_calculate_shipping_cost_01_normal_example():
    result = calculate_shipping_cost(subtotal=10, weight_kg=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160'




def test_calculate_shipping_cost_05_negative_subtotal():
    result = calculate_shipping_cost(subtotal=-1, weight_kg=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160'



def test_calculate_shipping_cost_08_zero_weight_kg():
    result = calculate_shipping_cost(subtotal=10, weight_kg=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '60'


