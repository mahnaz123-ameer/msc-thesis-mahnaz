from driver import get_online_drivers
import json
import pytest


def test_get_online_drivers_01_normal_example():
    result = get_online_drivers(drivers={'DRI001': {'online': True}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"DRI001": {"online": true}}'

def test_get_online_drivers_02_empty_drivers():
    result = get_online_drivers(drivers={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_online_drivers_03_none_input_drivers():
    with pytest.raises(AttributeError):
        get_online_drivers(drivers=None)

def test_get_online_drivers_04_unmatched_key_drivers():
    with pytest.raises(TypeError):
        get_online_drivers(drivers={'__edge__': 1})

def test_get_online_drivers_additional_05_alternate_mapping_drivers():
    with pytest.raises(TypeError):
        get_online_drivers(drivers={'__case_0__': 0})

def test_get_online_drivers_additional_06_alternate_mapping_drivers():
    with pytest.raises(TypeError):
        get_online_drivers(drivers={'__case_1__': 1})

def test_get_online_drivers_additional_07_alternate_mapping_drivers():
    with pytest.raises(TypeError):
        get_online_drivers(drivers={'__case_2__': 2})

def test_get_online_drivers_additional_08_alternate_mapping_drivers():
    with pytest.raises(TypeError):
        get_online_drivers(drivers={'__case_3__': 3})

def test_get_online_drivers_additional_09_alternate_mapping_drivers():
    with pytest.raises(TypeError):
        get_online_drivers(drivers={'__case_4__': 4})

def test_get_online_drivers_additional_10_alternate_mapping_drivers():
    with pytest.raises(TypeError):
        get_online_drivers(drivers={'__case_5__': 5})
