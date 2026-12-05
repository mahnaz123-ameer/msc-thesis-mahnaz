import typing
import types
from typing import Any, List, Dict, Union, Generic, TypeVar
import pytest

from pydantic._internal._typing_extra import is_generic_alias

T = TypeVar('T')

class MyGeneric(Generic[T]):
    pass

def test_types_generic_alias():
    # Python 3.9+ built-in generic alias, e.g., list[int]
    alias = list[int]
    assert is_generic_alias(alias) is True


def test_typing_generic_alias():
    # typing generic alias, e.g., List[int], Dict[str, int]
    assert is_generic_alias(List[int]) is True
    assert is_generic_alias(Dict[str, int]) is True


def test_user_defined_generic_alias():
    # Instantiated user-defined generic class
    assert is_generic_alias(MyGeneric[int]) is True


def test_not_generic_alias_builtin_types():
    # Standard classes and types are not generic aliases
    assert is_generic_alias(int) is False
    assert is_generic_alias(str) is False
    assert is_generic_alias(list) is False
    assert is_generic_alias(dict) is False


def test_not_generic_alias_unparameterized_generic():
    # A generic class itself without parameters is not an alias
    assert is_generic_alias(MyGeneric) is False


def test_not_generic_alias_typing_constructs():
    # Other typing constructs might not be _GenericAlias instances directly
    assert is_generic_alias(Union[int, str]) is False
    assert is_generic_alias(Any) is False
    
    # Optional[int] is usually Union[int, NoneType]
    assert is_generic_alias(typing.Optional[int]) is False


def test_not_generic_alias_instances():
    # Instances of objects are not generic aliases
    assert is_generic_alias(123) is False
    assert is_generic_alias("hello") is False
    assert is_generic_alias([1, 2, 3]) is False


def test_edge_cases_none_and_other_objects():
    assert is_generic_alias(None) is False
    assert is_generic_alias(object) is False
    assert is_generic_alias(types.ModuleType("foo")) is False
