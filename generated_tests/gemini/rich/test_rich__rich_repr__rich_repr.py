from typing import Any
import pytest
from rich.repr import rich_repr


def test_rich_repr_as_class_decorator() -> None:
    """Test using @rich_repr directly on a class without parentheses."""
    @rich_repr
    class DummyClass:
        def __rich_repr__(self) -> Any:
            yield "value"

    assert hasattr(DummyClass, "__rich_repr__")
    
    instance = DummyClass()
    assert list(instance.__rich_repr__()) == ["value"]


def test_rich_repr_called_without_arguments() -> None:
    """Test using @rich_repr() as a class decorator with empty parentheses."""
    @rich_repr()
    class DummyClass:
        def __rich_repr__(self) -> Any:
            yield "value"

    assert hasattr(DummyClass, "__rich_repr__")
    
    instance = DummyClass()
    assert list(instance.__rich_repr__()) == ["value"]


def test_rich_repr_with_arguments() -> None:
    """Test using @rich_repr with keyword arguments (e.g., angular=True)."""
    @rich_repr(angular=True)
    class DummyClass:
        pass

    assert getattr(DummyClass, "__rich_repr__").angular is True


def test_rich_repr_multiple_arguments() -> None:
    """Test @rich_repr with multiple keyword arguments if supported."""
    @rich_repr(angular=False, summarize=True)
    class DummyClass:
        pass

    assert getattr(DummyClass, "__rich_repr__").angular is False
    assert getattr(DummyClass, "__rich_repr__").summarize is True


def test_rich_repr_invalid_usage_non_class() -> None:
    """Test that passing an invalid type (e.g., an int) raises an appropriate error."""
    with pytest.raises(TypeError):
        # Type checkers would flag this, but runtime behavior should handle it or fail gracefully.
        rich_repr(123)  # type: ignore[arg-type]


def test_rich_repr_invalid_call_non_class() -> None:
    """Test that calling rich_repr() incorrectly or on a non-class raises an error."""
    decorator = rich_repr()
    with pytest.raises(TypeError):
        decorator("not a class")  # type: ignore[arg-type]
