from pydantic._internal._core_utils import pretty_print_core_schema
import json
import pytest


def test_pretty_print_core_schema_01_normal_example():
    result = pretty_print_core_schema(val=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_pretty_print_core_schema_02_empty_value_val():
    result = pretty_print_core_schema(val='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_pretty_print_core_schema_03_zero_value_val():
    result = pretty_print_core_schema(val=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_pretty_print_core_schema_04_default_max_depth():
    result = pretty_print_core_schema(val=None, max_depth=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_pretty_print_core_schema_05_zero_max_depth():
    result = pretty_print_core_schema(val=None, max_depth=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_pretty_print_core_schema_06_one_max_depth():
    result = pretty_print_core_schema(val=None, max_depth=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_pretty_print_core_schema_07_max_depth():
    result = pretty_print_core_schema(val=None, max_depth=100)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_pretty_print_core_schema_08_negative_max_depth():
    result = pretty_print_core_schema(val=None, max_depth=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_pretty_print_core_schema_09_lower_boundary_max_depth():
    result = pretty_print_core_schema(val=None, max_depth=9)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_pretty_print_core_schema_10_upper_boundary_max_depth():
    result = pretty_print_core_schema(val=None, max_depth=11)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
