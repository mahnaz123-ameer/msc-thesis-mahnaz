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






