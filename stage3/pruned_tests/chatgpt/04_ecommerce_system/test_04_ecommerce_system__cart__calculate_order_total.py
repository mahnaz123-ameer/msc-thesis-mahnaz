from cart import calculate_order_total
import json
import pytest


def test_calculate_order_total_01_normal_example():
    result = calculate_order_total(subtotal=10, shipping=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '20'




def test_calculate_order_total_05_negative_subtotal():
    result = calculate_order_total(subtotal=-1, shipping=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'





