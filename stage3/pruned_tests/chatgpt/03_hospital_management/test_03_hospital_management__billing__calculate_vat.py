from billing import calculate_vat
import json
import pytest



def test_calculate_vat_02_zero_amount():
    result = calculate_vat(amount=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'




def test_calculate_vat_06_negative_amount():
    result = calculate_vat(amount=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_vat_07_lower_boundary_amount():
    result = calculate_vat(amount=999)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '149.85'


def test_calculate_vat_09_vat_percent():
    result = calculate_vat(amount=1000, vat_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100.0'

def test_calculate_vat_10_zero_vat_percent():
    result = calculate_vat(amount=1000, vat_percent=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'
