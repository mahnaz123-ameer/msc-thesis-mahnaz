import sys
import io
import pytest
from unittest import mock
from click._compat import get_text_stderr


def test_get_text_stderr_normal():
    """Test normal execution of get_text_stderr returning a text IO stream."""
    stream = get_text_stderr()
    assert hasattr(stream, "write")
    assert hasattr(stream, "read")


def test_get_text_stderr_with_encoding_and_errors():
    """Test get_text_stderr with custom encoding and error handling parameters."""
    stream = get_text_stderr(encoding="utf-8", errors="replace")
    assert stream is not None


@mock.patch("click._compat._get_windows_console_stream")
def test_windows_console_stream_returned(mock_get_windows_console):
    """Test when _get_windows_console_stream returns a valid stream, it is returned directly."""
    mock_stream = io.StringIO("mock windows console")
    mock_get_windows_console.return_value = mock_stream

    stream = get_text_stderr(encoding="utf-8", errors="strict")
    assert stream is mock_stream
    mock_get_windows_console.assert_called_once_with(sys.stderr, "utf-8", "strict")


@mock.patch("click._compat._get_windows_console_stream", return_value=None)
@mock.patch("click._compat._force_correct_text_writer")
def test_fallback_to_force_correct_text_writer(mock_force_writer, mock_get_windows_console):
    """Test fallback to _force_correct_text_writer when _get_windows_console_stream returns None."""
    mock_stream = io.StringIO("fallback stream")
    mock_force_writer.return_value = mock_stream

    stream = get_text_stderr(encoding="ascii", errors="ignore")
    assert stream is mock_stream
    mock_get_windows_console.assert_called_once_with(sys.stderr, "ascii", "ignore")
    mock_force_writer.assert_called_once_with(sys.stderr, "ascii", "ignore", force_writable=True)
