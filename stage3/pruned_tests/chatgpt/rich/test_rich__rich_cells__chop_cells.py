from rich.cells import chop_cells
import json
import pytest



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



def test_chop_cells_07_none_input_text():
    with pytest.raises(TypeError):
        chop_cells(text=None, width=3)



def test_chop_cells_10_zero_width():
    with pytest.raises(ValueError):
        chop_cells(text='', width=0)
