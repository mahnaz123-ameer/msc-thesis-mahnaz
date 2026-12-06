from rich.cells import set_cell_size
import json
import pytest


def test_set_cell_size_01_normal_example():
    result = set_cell_size(text='foo', total=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'



def test_set_cell_size_04_from_the_library_s_tests_text():
    result = set_cell_size(text='😽😽', total=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'



def test_set_cell_size_07_none_input_text():
    with pytest.raises(TypeError):
        set_cell_size(text=None, total=0)



