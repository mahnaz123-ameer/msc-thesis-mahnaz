from billing import calculate_outstanding_payment
import json
import pytest



def test_calculate_outstanding_payment_02_zero_total_bill():
    result = calculate_outstanding_payment(total_bill=0, advance_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'



def test_calculate_outstanding_payment_05_negative_total_bill():
    result = calculate_outstanding_payment(total_bill=-1, advance_paid=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_outstanding_payment_08_zero_advance_paid():
    result = calculate_outstanding_payment(total_bill=10, advance_paid=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'


