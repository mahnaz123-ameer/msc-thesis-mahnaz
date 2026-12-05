from pydantic._internal._validators import import_string
import json
import pytest


def test_import_string_01_normal_example():
    result = import_string(value='os.path')
    assert type(result).__name__ == 'module'

def test_import_string_02_none_input_value():
    result = import_string(value=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_import_string_03_empty_value_value():
    with pytest.raises(Exception):
        import_string(value='')

def test_import_string_04_zero_value_value():
    result = import_string(value=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_import_string_additional_05_edge_value_value():
    result = import_string(value=1)
    assert type(result).__name__ == 'int'

def test_import_string_additional_06_edge_value_value():
    result = import_string(value=[])
    assert type(result).__name__ == 'list'

def test_import_string_additional_07_edge_value_value():
    result = import_string(value={})
    assert type(result).__name__ == 'dict'

def test_import_string_edge_08():
    result = import_string(value=-1)
    assert type(result).__name__ == 'int'


def test_import_string_edge_09():
    result = import_string(value=1.5)
    assert type(result).__name__ == 'float'


def test_import_string_edge_10():
    result = import_string(value=True)
    assert type(result).__name__ == 'bool'
