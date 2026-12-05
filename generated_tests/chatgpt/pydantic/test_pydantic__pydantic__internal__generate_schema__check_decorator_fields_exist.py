from pydantic._internal._generate_schema import check_decorator_fields_exist
import json
import pytest


def test_check_decorator_fields_exist_01_normal_example():
    result = check_decorator_fields_exist(decorators=[], fields=['hello'])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_decorator_fields_exist_02_list_of_numbers_decorators():
    with pytest.raises(AttributeError):
        check_decorator_fields_exist(decorators=[1, 2, 3], fields=['hello'])

def test_check_decorator_fields_exist_03_list_of_texts_decorators():
    with pytest.raises(AttributeError):
        check_decorator_fields_exist(decorators=['a', 'b'], fields=['hello'])

def test_check_decorator_fields_exist_04_none_input_decorators():
    with pytest.raises(TypeError):
        check_decorator_fields_exist(decorators=None, fields=['hello'])

def test_check_decorator_fields_exist_05_single_element_decorators():
    with pytest.raises(AttributeError):
        check_decorator_fields_exist(decorators=[1], fields=['hello'])

def test_check_decorator_fields_exist_06_duplicate_elements_decorators():
    with pytest.raises(AttributeError):
        check_decorator_fields_exist(decorators=[1, 1], fields=['hello'])

def test_check_decorator_fields_exist_07_empty_list_fields():
    result = check_decorator_fields_exist(decorators=[], fields=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_decorator_fields_exist_08_list_of_numbers_fields():
    result = check_decorator_fields_exist(decorators=[], fields=[1, 2, 3])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_decorator_fields_exist_09_list_of_texts_fields():
    result = check_decorator_fields_exist(decorators=[], fields=['a', 'b'])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_decorator_fields_exist_10_none_input_fields():
    with pytest.raises(TypeError):
        check_decorator_fields_exist(decorators=[], fields=None)
