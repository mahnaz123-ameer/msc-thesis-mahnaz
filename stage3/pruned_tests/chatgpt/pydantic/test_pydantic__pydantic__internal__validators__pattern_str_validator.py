from pydantic._internal._validators import pattern_str_validator
import json
import pytest


def test_pattern_str_validator_01_normal_example():
    with pytest.raises(Exception):
        pattern_str_validator(None)

def test_pattern_str_validator_02_empty_value_input_value():
    result = pattern_str_validator('')
    assert type(result).__name__ == 'Pattern'

def test_pattern_str_validator_03_zero_value_input_value():
    with pytest.raises(Exception):
        pattern_str_validator(0)

def test_pattern_str_validator_additional_04_edge_value_input_value():
    with pytest.raises(Exception):
        pattern_str_validator(1)

def test_pattern_str_validator_additional_05_edge_value_input_value():
    with pytest.raises(Exception):
        pattern_str_validator([])

def test_pattern_str_validator_additional_06_edge_value_input_value():
    with pytest.raises(Exception):
        pattern_str_validator({})

def test_pattern_str_validator_edge_07():
    with pytest.raises(Exception):
        pattern_str_validator(-1)


def test_pattern_str_validator_edge_08():
    with pytest.raises(Exception):
        pattern_str_validator(1.5)


def test_pattern_str_validator_edge_09():
    with pytest.raises(Exception):
        pattern_str_validator(True)


def test_pattern_str_validator_edge_10():
    with pytest.raises(Exception):
        pattern_str_validator(False)
