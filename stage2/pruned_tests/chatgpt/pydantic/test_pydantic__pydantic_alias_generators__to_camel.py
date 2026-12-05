from pydantic.alias_generators import to_camel
import json
import pytest


def test_to_camel_01_normal_example():
    result = to_camel(snake='alreadyCamel')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"alreadyCamel"'

def test_to_camel_02_from_the_library_s_tests_snake():
    result = to_camel(snake='snake_to_camel')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"snakeToCamel"'

def test_to_camel_03_from_the_library_s_tests_snake():
    result = to_camel(snake='i_like_turtles')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"iLikeTurtles"'

def test_to_camel_04_from_the_library_s_tests_snake():
    result = to_camel(snake='a')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"a"'

def test_to_camel_05_from_the_library_s_tests_snake():
    result = to_camel(snake='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_to_camel_06_example_snake():
    result = to_camel(snake='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello"'

def test_to_camel_07_missing_value_snake():
    result = to_camel(snake='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__"'

def test_to_camel_08_none_input_snake():
    with pytest.raises(TypeError):
        to_camel(snake=None)

def test_to_camel_09_alternate_value_snake():
    result = to_camel(snake='alreadyCamel_edge')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"alreadycamelEdge"'

def test_to_camel_additional_10_edge_string_snake():
    result = to_camel(snake='edge')
    assert type(result).__name__ == 'str'
