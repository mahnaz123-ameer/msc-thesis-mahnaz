from click.globals import resolve_color_default
import json
import pytest


def test_resolve_color_default_01_normal_example():
    result = resolve_color_default()
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_resolve_color_default_02_default_color():
    result = resolve_color_default(color=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_resolve_color_default_03_no_color():
    result = resolve_color_default(color=False)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
