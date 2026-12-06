from contextlib import contextmanager
import pytest

from attr.validators import disabled


# Mock or access the underlying mechanism if needed.
# Since get_run_validators and set_run_validators are typically internal to attr.validators,
# we import them or test the observable behavior of the disabled context manager.
from attr.validators import get_run_validators, set_run_validators


def test_disabled_basic():
    """Test that the disabled context manager sets run_validators to False and restores it."""
    # Ensure starting state is True (default)
    set_run_validators(True)
    assert get_run_validators() is True

    with disabled():
        assert get_run_validators() is False

    assert get_run_validators() is True


def test_disabled_nesting():
    """Test that the disabled context manager is nestable (version 26.1.0+ change)."""
    set_run_validators(True)
    assert get_run_validators() is True

    with disabled():
        assert get_run_validators() is False
        with disabled():
            assert get_run_validators() is False
        assert get_run_validators() is False

    assert get_run_validators() is True


def test_disabled_restores_on_exception():
    """Test that run_validators is properly restored even if an exception occurs inside the context."""
    set_run_validators(True)
    assert get_run_validators() is True

    with pytest.raises(ValueError, match="test error"):
        with disabled():
            assert get_run_validators() is False
            raise ValueError("test error")

    assert get_run_validators() is True


def test_disabled_when_already_disabled():
    """Test behavior when entering the context manager while validators are already disabled."""
    set_run_validators(False)
    assert get_run_validators() is False

    with disabled():
        assert get_run_validators() is False

    # Should remain disabled because the outer state was False
    assert get_run_validators() is False

    # Clean up
    set_run_validators(True)
