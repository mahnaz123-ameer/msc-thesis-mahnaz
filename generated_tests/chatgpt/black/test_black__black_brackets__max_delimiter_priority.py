from black.brackets import max_delimiter_priority
import json
import pytest


def test_max_delimiter_priority_01_normal_example():
    result = max_delimiter_priority(children=[])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_max_delimiter_priority_02_list_of_numbers_children():
    with pytest.raises(AttributeError):
        max_delimiter_priority(children=[1, 2, 3])

def test_max_delimiter_priority_03_list_of_texts_children():
    with pytest.raises(AttributeError):
        max_delimiter_priority(children=['a', 'b'])

def test_max_delimiter_priority_04_none_input_children():
    with pytest.raises(TypeError):
        max_delimiter_priority(children=None)

def test_max_delimiter_priority_05_single_element_children():
    with pytest.raises(AttributeError):
        max_delimiter_priority(children=[1])

def test_max_delimiter_priority_06_duplicate_elements_children():
    with pytest.raises(AttributeError):
        max_delimiter_priority(children=[1, 1])
