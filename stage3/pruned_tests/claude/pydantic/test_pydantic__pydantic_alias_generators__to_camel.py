import pytest

from pydantic.alias_generators import to_camel


@pytest.mark.parametrize(
    'snake,expected',
    [
        
        
        
        ('single', 'single'),
        
    ],
)
def test_basic_conversion(snake, expected):
    assert to_camel(snake) == expected


def test_already_camel_case_unchanged():
    assert to_camel('alreadyCamel') == 'alreadyCamel'
    assert to_camel('someLongName') == 'someLongName'




def test_pascal_case_becomes_camel():
    assert to_camel('PascalCase') == 'pascalCase'




def test_digits_inside():
    assert to_camel('field_1') == 'field1'
    assert to_camel('version2') == 'version2'




def test_camel_with_digit_then_lowercase_processed():
    assert to_camel('area51abc') == 'area51Abc'








def test_returns_str():
    assert isinstance(to_camel('a_b'), str)


def test_idempotent():
    once = to_camel('my_variable_name')
    assert to_camel(once) == once


def test_non_string_raises():
    with pytest.raises(TypeError):
        to_camel(None)
    with pytest.raises(TypeError):
        to_camel(123)
