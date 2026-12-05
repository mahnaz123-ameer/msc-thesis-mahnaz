from ride import get_active_rides
import json
import pytest


def test_get_active_rides_01_normal_example():
    result = get_active_rides(rides={'RID001': {'status': 'requested'}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"RID001": {"status": "requested"}}'

def test_get_active_rides_02_empty_rides():
    result = get_active_rides(rides={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_active_rides_03_none_input_rides():
    with pytest.raises(AttributeError):
        get_active_rides(rides=None)

def test_get_active_rides_04_unmatched_key_rides():
    with pytest.raises(TypeError):
        get_active_rides(rides={'__edge__': 1})

def test_get_active_rides_additional_05_alternate_mapping_rides():
    with pytest.raises(TypeError):
        get_active_rides(rides={'__case_0__': 0})

def test_get_active_rides_additional_06_alternate_mapping_rides():
    with pytest.raises(TypeError):
        get_active_rides(rides={'__case_1__': 1})

def test_get_active_rides_additional_07_alternate_mapping_rides():
    with pytest.raises(TypeError):
        get_active_rides(rides={'__case_2__': 2})

def test_get_active_rides_additional_08_alternate_mapping_rides():
    with pytest.raises(TypeError):
        get_active_rides(rides={'__case_3__': 3})

def test_get_active_rides_additional_09_alternate_mapping_rides():
    with pytest.raises(TypeError):
        get_active_rides(rides={'__case_4__': 4})

def test_get_active_rides_additional_10_alternate_mapping_rides():
    with pytest.raises(TypeError):
        get_active_rides(rides={'__case_5__': 5})
