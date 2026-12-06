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






def test_to_camel_08_none_input_snake():
    with pytest.raises(TypeError):
        to_camel(snake=None)


def test_to_camel_additional_10_edge_string_snake():
    result = to_camel(snake='edge')
    assert type(result).__name__ == 'str'
