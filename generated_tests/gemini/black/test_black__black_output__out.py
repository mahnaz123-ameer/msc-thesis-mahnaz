from unittest.mock import patch
import pytest

from black.output import out


@pytest.fixture
def mock_out_impl():
    """Fixture to mock the underlying _out implementation used by out."""
    with patch("black.output._out") as mock:
        yield mock


def test_out_default_arguments(mock_out_impl):
    """Test calling out with default arguments (no message, nl=True, no styles)."""
    out()
    mock_out_impl.assert_called_once_with(None, nl=True)


def test_out_normal_message(mock_out_impl):
    """Test calling out with a normal string message."""
    out("Hello, World!")
    mock_out_impl.assert_called_once_with("Hello, World!", nl=True)


def test_out_explicit_newline_false(mock_out_impl):
    """Test calling out with nl=False."""
    out("Loading", nl=False)
    mock_out_impl.assert_called_once_with("Loading", nl=False)


def test_out_explicit_newline_true(mock_out_impl):
    """Test calling out with nl=True explicitly."""
    out("Finished", nl=True)
    mock_out_impl.assert_called_once_with("Finished", nl=True)


def test_out_with_styles(mock_out_impl):
    """Test calling out with various style keyword arguments."""
    out("Error message", fg="red", bold=True)
    mock_out_impl.assert_called_once_with("Error message", nl=True, fg="red", bold=True)


def test_out_none_message(mock_out_impl):
    """Test calling out with explicitly passed None as message."""
    out(message=None, nl=False, fg="blue")
    mock_out_impl.assert_called_once_with(None, nl=False, fg="blue")


def test_out_empty_string(mock_out_impl):
    """Test calling out with an empty string message."""
    out("")
    mock_out_impl.assert_called_once_with("", nl=True)
