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
