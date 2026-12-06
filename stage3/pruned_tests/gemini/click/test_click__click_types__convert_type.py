import pytest

from click.types import Choice, FloatParamType, IntParamType, ParamType, StringParamType, convert_type


def test_convert_type_none_and_primitive_types():
    none_conv = convert_type(None)
    assert isinstance(none_conv, ParamType)

    int_conv = convert_type(int)
    assert isinstance(int_conv, ParamType)
    assert int_conv("42") == 42

    float_conv = convert_type(float)
    assert isinstance(float_conv, ParamType)
    assert float_conv("3.5") == 3.5

    str_conv = convert_type(str)
    assert isinstance(str_conv, ParamType)
    assert str_conv("hello") == "hello"


def test_convert_type_existing_param_type_and_collection_literals():
    existing = Choice(["a", "b"])
    assert convert_type(existing) is existing

    list_conv = convert_type(["x", "y"])
    assert isinstance(list_conv, ParamType)
    assert list_conv("x") == "x"


def test_convert_type_infers_from_default_when_ty_is_none():
    inferred_int = convert_type(None, default=10)
    assert isinstance(inferred_int, ParamType)
    assert inferred_int("7") == 7

    inferred_str = convert_type(None, default="abc")
    assert isinstance(inferred_str, ParamType)
    assert inferred_str("xyz") == "xyz"


def test_convert_type_empty_collection_and_bool_edge_cases():
    empty_list_conv = convert_type([])
    assert isinstance(empty_list_conv, ParamType)

    bool_conv = convert_type(bool)
    assert isinstance(bool_conv, ParamType)
    assert bool_conv("1") is True
    assert bool_conv("0") is False


def test_convert_type_invalid_inputs_raise_expected_exceptions():
    with pytest.raises((TypeError, ValueError)):
        convert_type(object())  # type: ignore[arg-type]

    with pytest.raises((TypeError, ValueError)):
        convert_type(12345)  # type: ignore[arg-type]
