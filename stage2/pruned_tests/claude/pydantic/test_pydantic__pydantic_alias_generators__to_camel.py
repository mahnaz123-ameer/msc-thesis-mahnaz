import pytest

from pydantic.alias_generators import to_camel


@pytest.mark.parametrize(
    'snake,expected',
    [
        ('snake_case', 'snakeCase'),
        ('hello_world_again', 'helloWorldAgain'),
        ('a_b_c', 'aBC'),
        ('single', 'single'),
        ('user_id', 'userId'),
    ],
)
def test_basic_conversion(snake, expected):
    assert to_camel(snake) == expected


def test_already_camel_case_unchanged():
    assert to_camel('alreadyCamel') == 'alreadyCamel'
    assert to_camel('someLongName') == 'someLongName'


def test_lowercase_word_unchanged():
    assert to_camel('word') == 'word'


def test_pascal_case_becomes_camel():
    assert to_camel('PascalCase') == 'pascalCase'


def test_upper_first_letter_snake():
    assert to_camel('Snake_case') == 'snakeCase'


def test_digits_inside():
    assert to_camel('field_1') == 'field1'
    assert to_camel('version2') == 'version2'


def test_digit_followed_by_lowercase():
    assert to_camel('snake_2_camel') == 'snake2Camel'


def test_camel_with_digit_then_lowercase_processed():
    assert to_camel('area51abc') == 'area51Abc'


def test_leading_underscore_preserved():
    assert to_camel('_private_field') == '_privateField'


def test_double_underscore_prefix():
    assert to_camel('__dunder_name') == '__dunderName'


def test_empty_string():
    assert to_camel('') == ''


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
