from loans import calculate_late_payment_penalty
import json
import pytest



def test_calculate_late_payment_penalty_02_zero_emi():
    result = calculate_late_payment_penalty(emi=0, days_late=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_late_payment_penalty_03_one_emi():
    result = calculate_late_payment_penalty(emi=1, days_late=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.2'


def test_calculate_late_payment_penalty_05_negative_emi():
    result = calculate_late_payment_penalty(emi=-1, days_late=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_late_payment_penalty_08_zero_days_late():
    result = calculate_late_payment_penalty(emi=10, days_late=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'


