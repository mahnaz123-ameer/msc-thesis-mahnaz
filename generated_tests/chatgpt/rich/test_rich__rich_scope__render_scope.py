from rich.scope import render_scope
import json
import pytest


def test_render_scope_01_normal_example():
    result = render_scope(scope={})
    assert type(result).__name__ == 'Panel'

def test_render_scope_02_scope():
    result = render_scope(scope={'key': 'value'})
    assert type(result).__name__ == 'Panel'

def test_render_scope_03_none_input_scope():
    with pytest.raises(AttributeError):
        render_scope(scope=None)

def test_render_scope_04_unmatched_key_scope():
    result = render_scope(scope={'__edge__': 1})
    assert type(result).__name__ == 'Panel'

def test_render_scope_05_no_sort_keys():
    result = render_scope(scope={}, sort_keys=False)
    assert type(result).__name__ == 'Panel'

def test_render_scope_06_none_input_sort_keys():
    result = render_scope(scope={}, sort_keys=None)
    assert type(result).__name__ == 'Panel'

def test_render_scope_07_yes_indent_guides():
    result = render_scope(scope={}, indent_guides=True)
    assert type(result).__name__ == 'Panel'

def test_render_scope_08_none_input_indent_guides():
    result = render_scope(scope={}, indent_guides=None)
    assert type(result).__name__ == 'Panel'

def test_render_scope_09_default_max_length():
    result = render_scope(scope={}, max_length=None)
    assert type(result).__name__ == 'Panel'

def test_render_scope_10_zero_max_length():
    result = render_scope(scope={}, max_length=0)
    assert type(result).__name__ == 'Panel'
