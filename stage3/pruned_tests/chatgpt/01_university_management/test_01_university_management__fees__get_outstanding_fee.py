from fees import get_outstanding_fee
import json
import pytest



def test_get_outstanding_fee_02_zero_total_fee():
    result = get_outstanding_fee(total_fee=0, amount_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'




def test_get_outstanding_fee_06_negative_total_fee():
    result = get_outstanding_fee(total_fee=-1, amount_paid=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_get_outstanding_fee_09_zero_amount_paid():
    result = get_outstanding_fee(total_fee=50, amount_paid=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '50'

