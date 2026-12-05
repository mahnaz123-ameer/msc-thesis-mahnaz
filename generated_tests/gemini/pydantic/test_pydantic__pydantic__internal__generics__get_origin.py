from typing import List, Dict, Generic, TypeVar
import typing_extensions
import pytest

from pydantic._internal._generics import get_origin

T = TypeVar('T')

class DummyGeneric(Generic[T]):
    pass

class CustomWithMetadata:
    __pydantic_generic_metadata__ = {'origin': DummyGeneric}

class CustomWithEmptyMetadata:
    __pydantic_generic_metadata__ = {}

def test_get_origin_with_pydantic_metadata():
    # Object has __pydantic_generic_metadata__ with 'origin'
    assert get_origin(CustomWithMetadata()) is DummyGeneric

def test_get_origin_with_empty_pydantic_metadata():
    # Object has __pydantic_generic_metadata__ without 'origin'
    assert get_origin(CustomWithEmptyMetadata()) is None

def test_get_origin_typing_alias():
    # Standard typing generics like List[int] should fall back to typing_extensions.get_origin
    origin = get_origin(List[int])
    assert origin is list

    origin_dict = get_origin(Dict[str, int])
    assert origin_dict is dict

def test_get_origin_non_generic():
    # Plain types or values should return None (just like typing_extensions.get_origin)
    assert get_origin(int) is None
    assert get_origin("not a type") is None
    assert get_origin(None) is None

def test_get_origin_invalid_inputs():
    # Edge cases where attributes might raise errors or non-standard inputs
    class BadAttribute:
        @property
        def __pydantic_generic_metadata__(self):
            raise AttributeError("fail")

    with pytest.raises(AttributeError):
        get_origin(BadAttribute())
