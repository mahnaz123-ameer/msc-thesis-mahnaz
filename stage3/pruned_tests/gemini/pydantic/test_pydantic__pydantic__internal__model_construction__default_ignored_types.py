import sys
import typing
from types import FunctionType
from typing_extensions import TypeAliasType
import pytest

from pydantic._internal._model_construction import default_ignored_types
from pydantic._internal._descriptors import PydanticDescriptorProxy
from pydantic.fields import ComputedFieldInfo


def test_default_ignored_types_is_tuple():
    """Test that default_ignored_types returns a tuple."""
    result = default_ignored_types()
    assert isinstance(result, tuple)


def test_default_ignored_types_contents():
    """Test that default_ignored_types contains all expected types."""
    result = default_ignored_types()

    expected_base_types = [
        FunctionType,
        property,
        classmethod,
        staticmethod,
        PydanticDescriptorProxy,
        ComputedFieldInfo,
        TypeAliasType,
    ]

    for expected in expected_base_types:
        assert expected in result

    if sys.version_info >= (3, 12):
        assert typing.TypeAliasType in result


def test_default_ignored_types_cached():
    """Test that default_ignored_types is decorated with @cache and returns the exact same object."""
    result1 = default_ignored_types()
    result2 = default_ignored_types()
    assert result1 is result2
