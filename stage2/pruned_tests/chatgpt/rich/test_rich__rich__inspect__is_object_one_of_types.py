from rich._inspect import is_object_one_of_types
import json
import pytest


def test_is_object_one_of_types_01_normal_example():
    result = is_object_one_of_types(obj='hi', fully_qualified_types_names=['builtins.str'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_object_one_of_types_02_none_input_obj():
    result = is_object_one_of_types(obj=None, fully_qualified_types_names=['builtins.str'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_object_one_of_types_03_empty_value_obj():
    result = is_object_one_of_types(obj='', fully_qualified_types_names=['builtins.str'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_object_one_of_types_04_zero_value_obj():
    result = is_object_one_of_types(obj=0, fully_qualified_types_names=['builtins.str'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_object_one_of_types_05_example_fully_qualified_types_names():
    result = is_object_one_of_types(obj='hi', fully_qualified_types_names=['hello'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_object_one_of_types_06_empty_list_fully_qualified_types_nam():
    result = is_object_one_of_types(obj='hi', fully_qualified_types_names=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_object_one_of_types_07_list_of_numbers_fully_qualified_type():
    result = is_object_one_of_types(obj='hi', fully_qualified_types_names=[1, 2, 3])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_object_one_of_types_08_list_of_texts_fully_qualified_types_():
    result = is_object_one_of_types(obj='hi', fully_qualified_types_names=['a', 'b'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_object_one_of_types_09_none_input_fully_qualified_types_nam():
    with pytest.raises(TypeError):
        is_object_one_of_types(obj='hi', fully_qualified_types_names=None)

def test_is_object_one_of_types_10_single_element_fully_qualified_types():
    result = is_object_one_of_types(obj='hi', fully_qualified_types_names=[1])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
