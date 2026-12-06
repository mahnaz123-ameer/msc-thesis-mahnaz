from billing import calculate_refund
import json
import pytest



def test_calculate_refund_02_zero_advance_paid():
    result = calculate_refund(advance_paid=0, services_rendered=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'



def test_calculate_refund_05_negative_advance_paid():
    result = calculate_refund(advance_paid=-1, services_rendered=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_refund_08_zero_services_rendered():
    result = calculate_refund(advance_paid=10, services_rendered=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'


