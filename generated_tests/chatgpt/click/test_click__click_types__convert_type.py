import pytest

from click.types import convert_type
from click.types import StringParamType


def test_convert_type_none_returns_string_param_type():
    result = convert_type(None)
    assert isinstance(result, StringParamType)


def test_convert_type_none_with_none_default_returns_string_param_type():
    result = convert_type(None, default=None)
    assert isinstance(result, StringParamType)


def test_convert_type_none_returns_new_instance_each_time():
    first = convert_type(None)
    second = convert_type(None)

    assert isinstance(first, StringParamType)
    assert isinstance(second, StringParamType)
    assert first is not second


def test_convert_type_none_result_is_string_param_type():
    result = convert_type(None)
    assert result.name == "text"


def test_convert_type_none_result_converts_string_values():
    result = convert_type(None)
    assert result.convert("hello", None, None) == "hello"


@pytest.mark.parametrize(
    "value",
    [
        "",
        "hello",
        "123",
        "hello world",
        "こんにちは",
        "line one\nline two",
    ],
)
def test_convert_type_none_result_preserves_string_values(value):
    result = convert_type(None)
    assert result.convert(value, None, None) == value


@pytest.mark.parametrize(
    "value",
    [
        0,
        1,
        123,
        3.14,
        True,
        False,
    ],
)
def test_convert_type_none_result_converts_non_string_values_to_strings(value):
    result = convert_type(None)
    assert result.convert(value, None, None) == str(value)


def test_convert_type_none_result_converts_none_value_to_empty_string():
    result = convert_type(None)
    assert result.convert(None, None, None) == ""


def test_convert_type_none_result_accepts_default_none():
    result = convert_type(None, default=None)
    assert isinstance(result, StringParamType)


def test_convert_type_none_result_is_usable_as_parameter_type():
    result = convert_type(None)

    assert result.convert("value", None, None) == "value"
    assert result.fail is not None
