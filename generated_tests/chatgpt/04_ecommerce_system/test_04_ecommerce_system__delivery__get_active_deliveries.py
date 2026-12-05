from delivery import get_active_deliveries
import json
import pytest


def test_get_active_deliveries_01_normal_example():
    result = get_active_deliveries(deliveries={'DEL001': {'status': 'dispatched'}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"DEL001": {"status": "dispatched"}}'

def test_get_active_deliveries_02_empty_deliveries():
    result = get_active_deliveries(deliveries={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_active_deliveries_03_none_input_deliveries():
    with pytest.raises(AttributeError):
        get_active_deliveries(deliveries=None)

def test_get_active_deliveries_04_unmatched_key_deliveries():
    with pytest.raises(TypeError):
        get_active_deliveries(deliveries={'__edge__': 1})

def test_get_active_deliveries_additional_05_alternate_mapping_deliveries():
    with pytest.raises(TypeError):
        get_active_deliveries(deliveries={'__case_0__': 0})

def test_get_active_deliveries_additional_06_alternate_mapping_deliveries():
    with pytest.raises(TypeError):
        get_active_deliveries(deliveries={'__case_1__': 1})

def test_get_active_deliveries_additional_07_alternate_mapping_deliveries():
    with pytest.raises(TypeError):
        get_active_deliveries(deliveries={'__case_2__': 2})

def test_get_active_deliveries_additional_08_alternate_mapping_deliveries():
    with pytest.raises(TypeError):
        get_active_deliveries(deliveries={'__case_3__': 3})

def test_get_active_deliveries_additional_09_alternate_mapping_deliveries():
    with pytest.raises(TypeError):
        get_active_deliveries(deliveries={'__case_4__': 4})

def test_get_active_deliveries_additional_10_alternate_mapping_deliveries():
    with pytest.raises(TypeError):
        get_active_deliveries(deliveries={'__case_5__': 5})
