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




def test_apply_scholarship_06_negative_fee():
    result = apply_scholarship(fee=-1, scholarship_percent=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_apply_scholarship_09_zero_scholarship_percent():
    result = apply_scholarship(fee=50, scholarship_percent=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '50.0'

