from rich.pretty import is_expandable
import json
import pytest


def test_is_expandable_01_normal_example():
    result = is_expandable(obj=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_expandable_02_empty_value_obj():
    result = is_expandable(obj='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_expandable_03_zero_value_obj():
    result = is_expandable(obj=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
