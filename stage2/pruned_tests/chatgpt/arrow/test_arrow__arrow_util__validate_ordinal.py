from arrow.util import validate_ordinal
import json
import pytest


def test_validate_ordinal_01_normal_example():
    result = validate_ordinal(value=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_ordinal_02_none_input_value():
    with pytest.raises(TypeError):
        validate_ordinal(value=None)

def test_validate_ordinal_03_empty_value_value():
    with pytest.raises(TypeError):
        validate_ordinal(value='')

def test_validate_ordinal_04_zero_value_value():
    with pytest.raises(ValueError):
        validate_ordinal(value=0)

def test_validate_ordinal_additional_05_edge_value_value():
    with pytest.raises(TypeError):
        validate_ordinal(value=[])

def test_validate_ordinal_additional_06_edge_value_value():
    with pytest.raises(TypeError):
        validate_ordinal(value={})

def test_validate_ordinal_edge_07():
    with pytest.raises(ValueError):
        validate_ordinal(value=-1)


def test_validate_ordinal_edge_08():
    with pytest.raises(TypeError):
        validate_ordinal(value=1.5)


def test_validate_ordinal_edge_09():
    with pytest.raises(TypeError):
        validate_ordinal(value=True)


def test_validate_ordinal_edge_10():
    with pytest.raises(TypeError):
        validate_ordinal(value=False)
