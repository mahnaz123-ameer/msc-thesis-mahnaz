from payment import get_failed_payments
import json
import pytest


def test_get_failed_payments_01_normal_example():
    result = get_failed_payments(payments={'PAY001': {'status': 'active'}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_failed_payments_02_empty_payments():
    result = get_failed_payments(payments={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_failed_payments_03_none_input_payments():
    with pytest.raises(AttributeError):
        get_failed_payments(payments=None)

def test_get_failed_payments_04_unmatched_key_payments():
    with pytest.raises(TypeError):
        get_failed_payments(payments={'__edge__': 1})






