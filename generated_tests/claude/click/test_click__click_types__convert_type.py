import pytest
import click

from click.types import convert_type


def test_none_returns_string():
    assert convert_type(None) is click.STRING


def test_str_type():
    assert convert_type(str) is click.STRING


def test_int_type():
    assert convert_type(int) is click.INT


def test_float_type():
    assert convert_type(float) is click.FLOAT


def test_bool_type():
    assert convert_type(bool) is click.BOOL


def test_guess_from_default_int():
    assert convert_type(None, 5) is click.INT


def test_guess_from_default_float():
    assert convert_type(None, 1.5) is click.FLOAT


def test_guess_from_default_bool():
    assert convert_type(None, True) is click.BOOL


def test_guess_from_default_str():
    assert convert_type(None, "abc") is click.STRING


def test_guess_from_tuple_default():
    result = convert_type(None, (1, "a"))
    assert isinstance(result, click.Tuple)
    assert result.types[0] is click.INT
    assert result.types[1] is click.STRING


def test_tuple_of_types():
    result = convert_type((int, str))
    assert isinstance(result, click.Tuple)
    assert [t for t in result.types] == [click.INT, click.STRING]


def test_param_type_instance_passthrough():
    choice = click.Choice(["a", "b"])
    assert convert_type(choice) is choice


def test_param_type_subclass_instantiated():
    result = convert_type(click.Path)
    assert isinstance(result, click.Path)


def test_custom_callable_wrapped_as_func_param_type():
    def to_upper(value):
        return value.upper()

    result = convert_type(to_upper)
    assert isinstance(result, click.types.FuncParamType)
    assert result.convert("abc", None, None) == "ABC"


def test_unknown_class_used_as_func():
    class Custom:
        def __init__(self, value):
            self.value = value

    result = convert_type(Custom)
    converted = result.convert("v", None, None)
    assert isinstance(converted, Custom)
    assert converted.value == "v"


def test_converted_types_convert_values():
    assert convert_type(int).convert("10", None, None) == 10
    assert convert_type(float).convert("2.5", None, None) == 2.5
    assert convert_type(bool).convert("yes", None, None) is True


def test_invalid_conversion_raises_bad_parameter():
    with pytest.raises(click.BadParameter):
        convert_type(int).convert("abc", None, None)


def test_empty_tuple_default_is_string():
    assert convert_type(None, ()) is click.STRING
