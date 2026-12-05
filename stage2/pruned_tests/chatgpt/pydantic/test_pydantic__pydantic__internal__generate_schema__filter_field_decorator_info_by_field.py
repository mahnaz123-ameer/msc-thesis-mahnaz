from pydantic._internal._generate_schema import filter_field_decorator_info_by_field
import json
import pytest


def test_filter_field_decorator_info_by_field_01_normal_example():
    result = filter_field_decorator_info_by_field(validator_functions=[], field='hello')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_filter_field_decorator_info_by_field_02_list_of_numbers_validator_functions():
    with pytest.raises(AttributeError):
        filter_field_decorator_info_by_field(validator_functions=[1, 2, 3], field='hello')

def test_filter_field_decorator_info_by_field_03_list_of_texts_validator_functions():
    with pytest.raises(AttributeError):
        filter_field_decorator_info_by_field(validator_functions=['a', 'b'], field='hello')

def test_filter_field_decorator_info_by_field_04_none_input_validator_functions():
    with pytest.raises(TypeError):
        filter_field_decorator_info_by_field(validator_functions=None, field='hello')

def test_filter_field_decorator_info_by_field_05_single_element_validator_functions():
    with pytest.raises(AttributeError):
        filter_field_decorator_info_by_field(validator_functions=[1], field='hello')

def test_filter_field_decorator_info_by_field_06_duplicate_elements_validator_functio():
    with pytest.raises(AttributeError):
        filter_field_decorator_info_by_field(validator_functions=[1, 1], field='hello')

def test_filter_field_decorator_info_by_field_07_empty_string_field():
    result = filter_field_decorator_info_by_field(validator_functions=[], field='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_filter_field_decorator_info_by_field_08_missing_value_field():
    result = filter_field_decorator_info_by_field(validator_functions=[], field='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_filter_field_decorator_info_by_field_09_none_input_field():
    result = filter_field_decorator_info_by_field(validator_functions=[], field=None)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_filter_field_decorator_info_by_field_10_alternate_value_field():
    result = filter_field_decorator_info_by_field(validator_functions=[], field='hello_edge')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
