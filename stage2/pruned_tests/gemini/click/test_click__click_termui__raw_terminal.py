from contextlib import nullcontext
from unittest.mock import patch
import pytest

from click.termui import raw_terminal


def test_raw_terminal_normal():
    """Test that raw_terminal successfully calls and returns the underlying implementation's context manager."""
    mock_context = nullcontext(1)
    
    with patch("click._termui_impl.raw_terminal", return_value=mock_context) as mock_f:
        with raw_terminal() as fd:
            assert fd == 1
        
        mock_f.assert_called_once()


def test_raw_terminal_edge_case_different_fd():
    """Test raw_terminal with a different file descriptor return value."""
    mock_context = nullcontext(0)
    
    with patch("click._termui_impl.raw_terminal", return_value=mock_context) as mock_f:
        with raw_terminal() as fd:
            assert fd == 0
        
        mock_f.assert_called_once()


def test_raw_terminal_exception_handling():
    """Test that exceptions inside the raw_terminal context are properly propagated."""
    class CustomError(Exception):
        pass

    # A mock context manager that yields an fd and propagates exceptions
    class MockContextManager:
        def __enter__(self):
            return 1
        def __exit__(self, exc_type, exc_val, exc_tb):
            return False

    with patch("click._termui_impl.raw_terminal", return_value=MockContextManager()):
        with pytest.raises(CustomError):
            with raw_terminal():
                raise CustomError("test exception")
