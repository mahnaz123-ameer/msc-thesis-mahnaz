from pydantic._internal._utils import all_identical
import json
import pytest


def test_all_identical_01_normal_example():
    result = all_identical(left=[], right=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_all_identical_02_list_of_numbers_left():
    result = all_identical(left=[1, 2, 3], right=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_all_identical_03_list_of_texts_left():
    result = all_identical(left=['a', 'b'], right=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_all_identical_04_none_input_left():
    with pytest.raises(TypeError):
        all_identical(left=None, right=[])

def test_all_identical_05_single_element_left():
    result = all_identical(left=[1], right=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_all_identical_06_duplicate_elements_left():
    result = all_identical(left=[1, 1], right=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_all_identical_07_list_of_numbers_right():
    result = all_identical(left=[], right=[1, 2, 3])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_all_identical_08_list_of_texts_right():
    result = all_identical(left=[], right=['a', 'b'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_all_identical_09_none_input_right():
    with pytest.raises(TypeError):
        all_identical(left=[], right=None)

def test_all_identical_10_single_element_right():
    result = all_identical(left=[], right=[1])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
