from typing import Dict, List, Optional, Tuple, Union
import pytest
import typing_extensions

from pydantic._internal._generics import get_args


class MockGenericMetadataWithArgs:
    __pydantic_generic_metadata__ = {'args': (int, str)}


class MockGenericMetadataWithoutArgs:
    __pydantic_generic_metadata__ = {'args': ()}


class MockGenericMetadataNoneArgs:
    __pydantic_generic_metadata__ = {'args': None}


def test_get_args_with_pydantic_metadata():
    # Test when the object has __pydantic_generic_metadata__ with arguments
    assert get_args(MockGenericMetadataWithArgs) == (int, str)


def test_get_args_with_pydantic_metadata_empty_args():
    # Test when the object has __pydantic_generic_metadata__ with empty arguments
    assert get_args(MockGenericMetadataWithoutArgs) == ()


def test_get_args_with_pydantic_metadata_none_args():
    # Test when the object has __pydantic_generic_metadata__ where args is None
    assert get_args(MockGenericMetadataNoneArgs) is None


def test_get_args_fallback_to_typing_extensions():
    # Test normal standard typing generic alias (e.g., List[int], Dict[str, float])
    assert get_args(List[int]) == (int,)
    assert get_args(Dict[str, float]) == (str, float)
    assert get_args(Union[int, str]) == (int, str)


def test_get_args_fallback_non_generic():
    # Test standard non-generic types which should return empty tuple or None via typing_extensions
    assert get_args(int) == ()
    assert get_args(str) == ()


def test_get_args_edge_cases():
    # Test edge cases like None or primitives without generic metadata
    assert get_args(None) == ()
    assert get_args(123) == ()
