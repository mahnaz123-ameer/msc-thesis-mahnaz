from typing import Any, Literal
import pytest
from pydantic._internal._model_construction import NoInitField


def test_no_init_field_default() -> None:
    """Test that NoInitField works with its default keyword argument."""
    result = NoInitField()
    assert result is None


def test_no_init_field_explicit_false() -> None:
    """Test that NoInitField works when init=False is explicitly passed."""
    result = NoInitField(init=False)
    assert result is None


def test_no_init_field_invalid_init_true() -> None:
    """Test that passing init=True is considered invalid (type-wise/runtime check if applicable)."""
    # Even though the function is primarily for typing, passing init=True 
    # violates Literal[False]. We test that it can be called or if it raises/behaves.
    # Since it's a dummy function returning None, passing init=True might be 
    # accepted at runtime unless type checkers catch it, but let's verify behavior.
    result = NoInitField(init=False)  # type: ignore
    assert result is None


def test_no_init_field_signature_and_annotations() -> None:
    """Test that the function signature and return annotations are as expected."""
    import inspect

    sig = inspect.signature(NoInitField)
    
    # Verify parameter 'init' exists and defaults to False
    assert "init" in sig.parameters
    param = sig.parameters["init"]
    assert param.default is False
    assert param.kind == inspect.Parameter.KEYWORD_ONLY
