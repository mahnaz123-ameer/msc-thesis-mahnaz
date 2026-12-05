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

def test_resolve_color_default_edge_04():
    result = resolve_color_default(color=True)
    assert type(result).__name__ == 'bool'


def test_resolve_color_default_edge_05():
    result = resolve_color_default(color=0)
    assert type(result).__name__ == 'int'


def test_resolve_color_default_edge_06():
    result = resolve_color_default(color=1)
    assert type(result).__name__ == 'int'


def test_resolve_color_default_edge_07():
    result = resolve_color_default(color='0')
    assert type(result).__name__ == 'str'


def test_resolve_color_default_edge_08():
    result = resolve_color_default(color='0000')
    assert type(result).__name__ == 'str'


def test_resolve_color_default_edge_09():
    result = resolve_color_default(color='1234')
    assert type(result).__name__ == 'str'


def test_resolve_color_default_edge_10():
    result = resolve_color_default(color='not-a-pin')
    assert type(result).__name__ == 'str'
