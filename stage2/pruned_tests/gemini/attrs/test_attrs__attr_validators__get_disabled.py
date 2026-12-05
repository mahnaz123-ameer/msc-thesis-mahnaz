import pytest
from attr.validators import get_disabled, set_run_validators


def test_get_disabled_returns_bool():
    """Test that get_disabled returns a boolean value."""
    result = get_disabled()
    assert isinstance(result, bool)


def test_get_disabled_when_validators_are_enabled():
    """Test that get_disabled returns False when validators are enabled (run_validators is True)."""
    # Ensure validators are enabled
    set_run_validators(True)
    try:
        assert get_disabled() is False
    finally:
        # Reset to default state
        set_run_validators(True)


def test_get_disabled_when_validators_are_disabled():
    """Test that get_disabled returns True when validators are disabled (run_validators is False)."""
    # Ensure validators are disabled
    set_run_validators(False)
    try:
        assert get_disabled() is True
    finally:
        # Reset to default state
        set_run_validators(True)
