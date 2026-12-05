from click.termui import echo_via_pager
import json
import pytest


def test_echo_via_pager_01_normal_example():
    result = echo_via_pager(text_or_generator=['hello'])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_echo_via_pager_02_empty_list_text_or_generator():
    result = echo_via_pager(text_or_generator=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_echo_via_pager_03_list_of_numbers_text_or_generator():
    result = echo_via_pager(text_or_generator=[1, 2, 3])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_echo_via_pager_04_list_of_texts_text_or_generator():
    result = echo_via_pager(text_or_generator=['a', 'b'])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_echo_via_pager_05_none_input_text_or_generator():
    with pytest.raises(TypeError):
        echo_via_pager(text_or_generator=None)

def test_echo_via_pager_06_single_element_text_or_generator():
    result = echo_via_pager(text_or_generator=[1])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_echo_via_pager_07_duplicate_elements_text_or_generator():
    result = echo_via_pager(text_or_generator=[1, 1])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_echo_via_pager_08_default_color():
    result = echo_via_pager(text_or_generator=['hello'], color=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_echo_via_pager_09_no_color():
    result = echo_via_pager(text_or_generator=['hello'], color=False)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_echo_via_pager_10_combined_boundary_inputs():
    result = echo_via_pager(text_or_generator=[], color=False)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
