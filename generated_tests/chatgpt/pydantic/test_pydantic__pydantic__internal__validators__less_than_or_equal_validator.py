from pydantic._internal._validators import less_than_or_equal_validator
import json
import pytest


def test_less_than_or_equal_validator_01_normal_example():
    with pytest.raises(TypeError):
        less_than_or_equal_validator(x=None, le=None)

def test_less_than_or_equal_validator_02_empty_value_x():
    with pytest.raises(TypeError):
        less_than_or_equal_validator(x='', le=None)

def test_less_than_or_equal_validator_03_zero_value_x():
    with pytest.raises(TypeError):
        less_than_or_equal_validator(x=0, le=None)

def test_less_than_or_equal_validator_04_empty_value_le():
    with pytest.raises(TypeError):
        less_than_or_equal_validator(x=None, le='')

def test_less_than_or_equal_validator_05_zero_value_le():
    with pytest.raises(TypeError):
        less_than_or_equal_validator(x=None, le=0)

def test_less_than_or_equal_validator_06_combined_boundary_inputs():
    with pytest.raises(TypeError):
        less_than_or_equal_validator(x='', le=0)

def test_less_than_or_equal_validator_07_combined_boundary_inputs():
    result = less_than_or_equal_validator(x=0, le=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_less_than_or_equal_validator_additional_08_edge_value_x():
    with pytest.raises(TypeError):
        less_than_or_equal_validator(x=1, le=None)

def test_less_than_or_equal_validator_additional_09_edge_value_x():
    with pytest.raises(TypeError):
        less_than_or_equal_validator(x=[], le=None)

def test_less_than_or_equal_validator_additional_10_edge_value_x():
    with pytest.raises(TypeError):
        less_than_or_equal_validator(x={}, le=None)
