from typing import Annotated, Any, List, Union
import pytest
from pydantic._internal._typing_extra import is_annotated


def test_is_annotated_normal():
    """Test that standard Annotated types return True."""
    assert is_annotated(Annotated[int, "metadata"]) is True
    assert is_annotated(Annotated[str, 1, 2, 3]) is True


def test_is_annotated_nested():
    """Test nested or complex Annotated types."""
    assert is_annotated(List[Annotated[int, "positive"]]) is False
    assert is_annotated(Annotated[List[int], "metadata"]) is True


def test_is_annotated_non_annotated():
    """Test that regular types and other typing constructs return False."""
    assert is_annotated(int) is False
    assert is_annotated(str) is False
    assert is_annotated(List[int]) is False
    assert is_annotated(Union[int, str]) is False
    assert is_annotated(Any) is False


def test_is_annotated_edge_cases():
    """Test edge cases such as None, primitives, and non-type objects."""
    assert is_annotated(None) is False
    assert is_annotated(123) is False
    assert is_annotated("string") is False
    assert is_annotated(object()) is False
