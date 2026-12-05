import pytest
from rich import get_console
from rich.console import Console
import rich


def test_get_console_returns_console_instance():
    """Test that get_console returns an instance of Console."""
    console = get_console()
    assert isinstance(console, Console)


def test_get_console_singleton():
    """Test that get_console returns the exact same global instance on multiple calls."""
    console1 = get_console()
    console2 = get_console()
    assert console1 is console2


def test_get_console_initializes_global():
    """Test that the global `_console` variable is properly set in the rich module."""
    # Temporarily reset the global console to test initialization
    original_console = rich._console
    try:
        rich._console = None
        console = get_console()
        assert rich._console is console
        assert isinstance(console, Console)
    finally:
        rich._console = original_console
