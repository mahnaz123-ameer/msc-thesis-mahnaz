from delivery import calculate_delivery_charge
import json
import pytest


def test_calculate_delivery_charge_01_normal_example():
    result = calculate_delivery_charge(weight_kg=10, zone='sample')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '370'

def test_calculate_delivery_charge_02_zero_weight_kg():
    result = calculate_delivery_charge(weight_kg=0, zone='sample')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100'



def test_calculate_delivery_charge_05_negative_weight_kg():
    result = calculate_delivery_charge(weight_kg=-1, zone='sample')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'





def test_calculate_delivery_charge_10_none_input_zone():
    result = calculate_delivery_charge(weight_kg=10, zone=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '370'
