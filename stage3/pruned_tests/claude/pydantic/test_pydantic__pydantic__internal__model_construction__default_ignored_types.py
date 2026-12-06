import sys
import types
import typing

import pytest

from pydantic._internal._model_construction import default_ignored_types


def test_returns_tuple():
    assert isinstance(default_ignored_types(), tuple)


def test_all_items_are_types():
    assert all(isinstance(t, type) for t in default_ignored_types())


@pytest.mark.parametrize("expected", [types.FunctionType, property, classmethod, staticmethod])
def test_contains_builtin_descriptor_types(expected):
    assert expected in default_ignored_types()


def test_contains_computed_field_info():
    from pydantic.fields import ComputedFieldInfo

    assert ComputedFieldInfo in default_ignored_types()


def test_contains_descriptor_proxy():
    names = {t.__name__ for t in default_ignored_types()}
    assert "PydanticDescriptorProxy" in names


def test_contains_type_alias_type():
    names = [t.__name__ for t in default_ignored_types()]
    assert "TypeAliasType" in names


@pytest.mark.skipif(sys.version_info < (3, 12), reason="typing.TypeAliasType needs 3.12+")
def test_contains_typing_type_alias_type_on_new_python():
    assert typing.TypeAliasType in default_ignored_types()


def test_length_matches_python_version():
    expected = 8 if sys.version_info >= (3, 12) else 7
    assert len(default_ignored_types()) == expected


def test_result_is_cached():
    assert default_ignored_types() is default_ignored_types()


def test_lambda_is_instance_of_ignored_type():
    assert isinstance(lambda: None, default_ignored_types())


def test_int_is_not_ignored():
    assert not isinstance(1, default_ignored_types())


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        default_ignored_types(1)
