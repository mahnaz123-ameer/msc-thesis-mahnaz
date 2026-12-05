from driver import get_drivers_by_vehicle_type
import json
import pytest


def test_get_drivers_by_vehicle_type_01_normal_example():
    result = get_drivers_by_vehicle_type(drivers={'DRI001': {'online': True, 'vehicle_type': 'standard'}}, vehicle_type='standard')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"DRI001": {"online": true, "vehicle_type": "standard"}}'

def test_get_drivers_by_vehicle_type_02_empty_drivers():
    result = get_drivers_by_vehicle_type(drivers={}, vehicle_type='standard')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_drivers_by_vehicle_type_03_none_input_drivers():
    with pytest.raises(AttributeError):
        get_drivers_by_vehicle_type(drivers=None, vehicle_type='standard')

def test_get_drivers_by_vehicle_type_04_unmatched_key_drivers():
    with pytest.raises(TypeError):
        get_drivers_by_vehicle_type(drivers={'__edge__': 1}, vehicle_type='standard')

def test_get_drivers_by_vehicle_type_05_empty_string_vehicle_type():
    result = get_drivers_by_vehicle_type(drivers={'DRI001': {'online': True, 'vehicle_type': 'standard'}}, vehicle_type='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_drivers_by_vehicle_type_06_missing_value_vehicle_type():
    result = get_drivers_by_vehicle_type(drivers={'DRI001': {'online': True, 'vehicle_type': 'standard'}}, vehicle_type='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_drivers_by_vehicle_type_07_none_input_vehicle_type():
    result = get_drivers_by_vehicle_type(drivers={'DRI001': {'online': True, 'vehicle_type': 'standard'}}, vehicle_type=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_drivers_by_vehicle_type_08_alternate_value_vehicle_type():
    result = get_drivers_by_vehicle_type(drivers={'DRI001': {'online': True, 'vehicle_type': 'standard'}}, vehicle_type='standard_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_drivers_by_vehicle_type_09_combined_boundary_inputs():
    result = get_drivers_by_vehicle_type(drivers={}, vehicle_type='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_drivers_by_vehicle_type_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_drivers_by_vehicle_type(drivers=None, vehicle_type='standard_edge')
