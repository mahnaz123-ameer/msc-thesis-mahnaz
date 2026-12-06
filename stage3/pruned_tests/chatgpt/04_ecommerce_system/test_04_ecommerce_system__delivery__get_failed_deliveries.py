from delivery import get_failed_deliveries
import json
import pytest


def test_get_failed_deliveries_01_normal_example():
    result = get_failed_deliveries(deliveries={'DEL001': {'status': 'active'}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_failed_deliveries_02_empty_deliveries():
    result = get_failed_deliveries(deliveries={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_failed_deliveries_03_none_input_deliveries():
    with pytest.raises(AttributeError):
        get_failed_deliveries(deliveries=None)

def test_get_failed_deliveries_04_unmatched_key_deliveries():
    with pytest.raises(TypeError):
        get_failed_deliveries(deliveries={'__edge__': 1})






