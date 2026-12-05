from rich.cells import chop_cells
import json
import pytest


def test_chop_cells_01_normal_example():
    result = chop_cells(text='', width=3)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_chop_cells_02_from_the_library_s_tests_text():
    result = chop_cells(text='あ1り234が5と6う78', width=3)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["あ1", "り2", "34", "が5", "と6", "う7", "8"]'

def test_chop_cells_03_from_the_library_s_tests_text():
    result = chop_cells(text='ありがとう', width=3)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["あ", "り", "が", "と", "う"]'

def test_chop_cells_04_from_the_library_s_tests_text():
    result = chop_cells(text='abcdefghijk', width=3)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["abc", "def", "ghi", "jk"]'

def test_chop_cells_05_example_text():
    result = chop_cells(text='hello world', width=3)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["hel", "lo ", "wor", "ld"]'

def test_chop_cells_06_missing_value_text():
    result = chop_cells(text='__missing__', width=3)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["__m", "iss", "ing", "__"]'

def test_chop_cells_07_none_input_text():
    with pytest.raises(TypeError):
        chop_cells(text=None, width=3)

def test_chop_cells_08_alternate_value_text():
    result = chop_cells(text='_edge', width=3)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["_ed", "ge"]'

def test_chop_cells_09_example_width():
    result = chop_cells(text='', width=1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_chop_cells_10_zero_width():
    with pytest.raises(ValueError):
        chop_cells(text='', width=0)
