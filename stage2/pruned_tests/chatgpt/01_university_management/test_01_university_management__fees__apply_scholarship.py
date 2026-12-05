from fees import apply_scholarship
import json
import pytest


def test_apply_scholarship_01_normal_example():
    result = apply_scholarship(fee=50, scholarship_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '45.0'

def test_apply_scholarship_02_zero_fee():
    result = apply_scholarship(fee=0, scholarship_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_apply_scholarship_03_one_fee():
    result = apply_scholarship(fee=1, scholarship_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.9'

def test_apply_scholarship_04_fee():
    result = apply_scholarship(fee=10, scholarship_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '9.0'

def test_apply_scholarship_05_fee():
    result = apply_scholarship(fee=100, scholarship_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '90.0'

def test_apply_scholarship_06_negative_fee():
    result = apply_scholarship(fee=-1, scholarship_percent=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_apply_scholarship_07_lower_boundary_fee():
    result = apply_scholarship(fee=49, scholarship_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '44.1'

def test_apply_scholarship_08_upper_boundary_fee():
    result = apply_scholarship(fee=51, scholarship_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '45.9'

def test_apply_scholarship_09_zero_scholarship_percent():
    result = apply_scholarship(fee=50, scholarship_percent=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '50.0'

def test_apply_scholarship_10_one_scholarship_percent():
    result = apply_scholarship(fee=50, scholarship_percent=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '49.5'
