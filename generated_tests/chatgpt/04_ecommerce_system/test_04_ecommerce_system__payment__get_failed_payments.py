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

def test_get_failed_payments_additional_05_alternate_mapping_payments():
    with pytest.raises(TypeError):
        get_failed_payments(payments={'__case_0__': 0})

def test_get_failed_payments_additional_06_alternate_mapping_payments():
    with pytest.raises(TypeError):
        get_failed_payments(payments={'__case_1__': 1})

def test_get_failed_payments_additional_07_alternate_mapping_payments():
    with pytest.raises(TypeError):
        get_failed_payments(payments={'__case_2__': 2})

def test_get_failed_payments_additional_08_alternate_mapping_payments():
    with pytest.raises(TypeError):
        get_failed_payments(payments={'__case_3__': 3})

def test_get_failed_payments_additional_09_alternate_mapping_payments():
    with pytest.raises(TypeError):
        get_failed_payments(payments={'__case_4__': 4})

def test_get_failed_payments_additional_10_alternate_mapping_payments():
    with pytest.raises(TypeError):
        get_failed_payments(payments={'__case_5__': 5})
