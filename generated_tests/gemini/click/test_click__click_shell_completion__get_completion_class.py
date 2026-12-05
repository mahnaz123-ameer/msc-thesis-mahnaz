import pytest
from click.shell_completion import get_completion_class, BashComplete


def test_get_completion_class_bash():
    """Test that requesting 'bash' completion returns the BashComplete class."""
    cls = get_completion_class("bash")
    assert cls is BashComplete


def test_get_completion_class_invalid_shell():
    """Test that requesting an invalid or unsupported shell raises a ValueError or KeyError.
    
    Depending on implementation, invalid strings should be rejected.
    """
    with pytest.raises((ValueError, KeyError, TypeError)):
        # Passing an invalid shell type should fail
        get_completion_class("unsupported_shell")  # type: ignore[arg-type]


def test_get_completion_class_case_sensitivity():
    """Test whether shell names are case-sensitive or if uppercase/mixedcase raises an error."""
    with pytest.raises((ValueError, KeyError, TypeError)):
        get_completion_class("BASH")  # type: ignore[arg-type]
