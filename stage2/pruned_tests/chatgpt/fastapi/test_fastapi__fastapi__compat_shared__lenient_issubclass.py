from fastapi._compat.shared import lenient_issubclass
import json
import pytest


def test_lenient_issubclass_01_normal_example():
    result = lenient_issubclass(cls=None, class_or_tuple=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_02_empty_value_cls():
    result = lenient_issubclass(cls='', class_or_tuple=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_03_zero_value_cls():
    result = lenient_issubclass(cls=0, class_or_tuple=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_04_nothing_none_class_or_tuple():
    result = lenient_issubclass(cls=None, class_or_tuple=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_05_list_of_numbers_class_or_tuple():
    result = lenient_issubclass(cls=None, class_or_tuple=[1, 2, 3])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_06_list_of_texts_class_or_tuple():
    result = lenient_issubclass(cls=None, class_or_tuple=['a', 'b'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_07_single_element_class_or_tuple():
    result = lenient_issubclass(cls=None, class_or_tuple=[1])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_08_duplicate_elements_class_or_tuple():
    result = lenient_issubclass(cls=None, class_or_tuple=[1, 1])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_09_combined_boundary_inputs():
    result = lenient_issubclass(cls='', class_or_tuple=[1, 2, 3])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_10_combined_boundary_inputs():
    result = lenient_issubclass(cls=0, class_or_tuple=[1])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
