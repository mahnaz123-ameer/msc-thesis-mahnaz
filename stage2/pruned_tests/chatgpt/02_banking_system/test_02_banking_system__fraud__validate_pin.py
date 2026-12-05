from fraud import validate_pin
import json
import pytest


def test_validate_pin_01_normal_example():
    result = validate_pin(stored_pin=True, entered_pin=True)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_validate_pin_02_no_stored_pin():
    result = validate_pin(stored_pin=False, entered_pin=True)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_validate_pin_03_none_input_stored_pin():
    result = validate_pin(stored_pin=None, entered_pin=True)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_validate_pin_04_no_entered_pin():
    result = validate_pin(stored_pin=True, entered_pin=False)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_validate_pin_05_none_input_entered_pin():
    result = validate_pin(stored_pin=True, entered_pin=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_validate_pin_06_combined_boundary_inputs():
    result = validate_pin(stored_pin=False, entered_pin=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_validate_pin_07_combined_boundary_inputs():
    result = validate_pin(stored_pin=None, entered_pin=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_validate_pin_additional_08_combined_edge_values():
    result = validate_pin(stored_pin=None, entered_pin=False)
    assert type(result).__name__ == 'bool'

def test_validate_pin_edge_09():
    result = validate_pin(stored_pin=0, entered_pin=True)
    assert type(result).__name__ == 'bool'


def test_validate_pin_edge_10():
    result = validate_pin(stored_pin=1, entered_pin=True)
    assert type(result).__name__ == 'bool'
