from rich.cells import set_cell_size
import json
import pytest


def test_set_cell_size_01_normal_example():
    result = set_cell_size(text='foo', total=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_set_cell_size_02_from_the_library_s_tests_text():
    result = set_cell_size(text='f', total=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_set_cell_size_03_from_the_library_s_tests_text():
    result = set_cell_size(text='', total=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_set_cell_size_04_from_the_library_s_tests_text():
    result = set_cell_size(text='😽😽', total=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_set_cell_size_05_example_text():
    result = set_cell_size(text='hello world', total=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_set_cell_size_06_missing_value_text():
    result = set_cell_size(text='__missing__', total=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_set_cell_size_07_none_input_text():
    with pytest.raises(TypeError):
        set_cell_size(text=None, total=0)

def test_set_cell_size_08_alternate_value_text():
    result = set_cell_size(text='foo_edge', total=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_set_cell_size_09_from_the_library_s_tests_total():
    result = set_cell_size(text='foo', total=2)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"fo"'

def test_set_cell_size_10_from_the_library_s_tests_total():
    result = set_cell_size(text='foo', total=3)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"foo"'
