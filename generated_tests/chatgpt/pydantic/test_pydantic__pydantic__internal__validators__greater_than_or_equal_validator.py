from pydantic._internal._validators import greater_than_or_equal_validator
import json
import pytest


def test_greater_than_or_equal_validator_01_normal_example():
    with pytest.raises(TypeError):
        greater_than_or_equal_validator(x=None, ge=None)

def test_greater_than_or_equal_validator_02_empty_value_x():
    with pytest.raises(TypeError):
        greater_than_or_equal_validator(x='', ge=None)

def test_greater_than_or_equal_validator_03_zero_value_x():
    with pytest.raises(TypeError):
        greater_than_or_equal_validator(x=0, ge=None)

def test_greater_than_or_equal_validator_04_empty_value_ge():
    with pytest.raises(TypeError):
        greater_than_or_equal_validator(x=None, ge='')

def test_greater_than_or_equal_validator_05_zero_value_ge():
    with pytest.raises(TypeError):
        greater_than_or_equal_validator(x=None, ge=0)

def test_greater_than_or_equal_validator_06_combined_boundary_inputs():
    with pytest.raises(TypeError):
        greater_than_or_equal_validator(x='', ge=0)

def test_greater_than_or_equal_validator_07_combined_boundary_inputs():
    result = greater_than_or_equal_validator(x=0, ge=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_greater_than_or_equal_validator_additional_08_edge_value_x():
    with pytest.raises(TypeError):
        greater_than_or_equal_validator(x=1, ge=None)

def test_greater_than_or_equal_validator_additional_09_edge_value_x():
    with pytest.raises(TypeError):
        greater_than_or_equal_validator(x=[], ge=None)

def test_greater_than_or_equal_validator_additional_10_edge_value_x():
    with pytest.raises(TypeError):
        greater_than_or_equal_validator(x={}, ge=None)
