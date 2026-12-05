import sys
import io
import pytest
from click._compat import get_text_stdin


def test_get_text_stdin_normal(monkeypatch):
    """Test standard behavior when stdin can be wrapped or read normally."""
    mock_stdin = io.StringIO("hello standard input")
    monkeypatch.setattr(sys, "stdin", mock_stdin)

    stream = get_text_stdin(encoding="utf-8", errors="strict")
    assert stream is not None
    # Depending on the platform/fallback, it should be readable and return content
    assert hasattr(stream, "read")


def test_get_text_stdin_with_windows_console(monkeypatch):
    """Test when _get_windows_console_stream returns a stream (e.g. Windows console)."""
    mock_stream = io.StringIO("windows console stream")
    
    # Mock _get_windows_console_stream to return our mock stream
    import click._compat
    monkeypatch.setattr(click._compat, "_get_windows_console_stream", lambda *args: mock_stream)

    stream = get_text_stdin(encoding="utf-8", errors="replace")
    assert stream is mock_stream


def test_get_text_stdin_defaults(monkeypatch):
    """Test calling get_text_stdin without explicit encoding or errors parameters."""
    mock_stdin = io.StringIO("default arguments")
    monkeypatch.setattr(sys, "stdin", mock_stdin)
    
    # Ensure _get_windows_console_stream returns None to fall through to _force_correct_text_reader
    import click._compat
    monkeypatch.setattr(click._compat, "_get_windows_console_stream", lambda *args: None)

    stream = get_text_stdin()
    assert stream is not None


def test_get_text_stdin_invalid_encoding(monkeypatch):
    """Test passing an invalid encoding raises an appropriate lookup or value error."""
    mock_stdin = io.StringIO("invalid encoding test")
    monkeypatch.setattr(sys, "stdin", mock_stdin)

    import click._compat
    monkeypatch.setattr(click._compat, "_get_windows_console_stream", lambda *args: None)

    with pytest.raises((LookupError, ValueError)):
        get_text_stdin(encoding="not-a-real-encoding")
