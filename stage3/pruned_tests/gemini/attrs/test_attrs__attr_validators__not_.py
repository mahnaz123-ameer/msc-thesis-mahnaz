import pytest
from attr.validators import not_

class MockAttribute:
    name = "test_attr"

def dummy_validator_success(inst, attr, value):
    """A validator that passes (does not raise)."""
    pass

def dummy_validator_fail_value(inst, attr, value):
    """A validator that fails by raising ValueError."""
    raise ValueError("Invalid value")

def dummy_validator_fail_type(inst, attr, value):
    """A validator that fails by raising TypeError."""
    raise TypeError("Invalid type")

def dummy_validator_fail_other(inst, attr, value):
    """A validator that fails by raising an uncaptured exception."""
    raise KeyError("Not captured")


def test_not_validator_success_when_wrapped_fails():
    """
    If the wrapped validator raises an expected exception (e.g., ValueError),
    not_() should suppress it and consider validation successful.
    """
    v = not_(dummy_validator_fail_value)
    # Should not raise anything
    v(None, MockAttribute(), 42)


def test_not_validator_raises_when_wrapped_succeeds():
    """
    If the wrapped validator succeeds (doesn't raise), not_() should raise ValueError.
    """
    v = not_(dummy_validator_success)
    with pytest.raises(ValueError) as exc_info:
        v(None, MockAttribute(), 42)
    
    assert "must raise" in str(exc_info.value)


def test_not_validator_passes_other_exceptions_through():
    """
    Exceptions not in exc_types should pass through unsuppressed.
    """
    v = not_(dummy_validator_fail_other)
    with pytest.raises(KeyError):
        v(None, MockAttribute(), 42)


def test_not_validator_custom_exc_types_tuple():
    """
    Custom exception types tuple can be specified.
    """
    v = not_(dummy_validator_fail_other, exc_types=(KeyError,))
    # Since KeyError is now captured, not_() should suppress it and fail validation
    with pytest.raises(ValueError):
        v(None, MockAttribute(), 42)


def test_not_validator_custom_exc_types_single():
    """
    A single exception type (not in a tuple) should be automatically converted.
    """
    v = not_(dummy_validator_fail_other, exc_types=KeyError)
    with pytest.raises(ValueError):
        v(None, MockAttribute(), 42)


def test_not_validator_custom_message():
    """
    A custom error message can be provided and formatted.
    """
    custom_msg = "Custom failure message for {validator}"
    v = not_(dummy_validator_success, msg=custom_msg)
    
    with pytest.raises(ValueError) as exc_info:
        v(None, MockAttribute(), 42)
    
    assert "Custom failure message for" in str(exc_info.value)
