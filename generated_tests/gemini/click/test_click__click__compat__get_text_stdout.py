import sys
import pytest
from unittest.mock import patch
from click._compat import get_text_stdout


def test_get_text_stdout_windows_console(monkeypatch):
    """Test when _get_windows_console_stream returns a stream (e.g. Windows console)."""
    mock_stream = object()
    
    # Mock _get_windows_console_stream to return a truthy value
    monkeypatch.setattr("click._compat._get_windows_console_stream", lambda *args: mock_stream)
    
    result = get_text_stdout(encoding="utf-8", errors="strict")
    assert result is mock_stream


def test_get_text_stdout_fallback(monkeypatch):
    """Test fallback to _force_correct_text_writer when windows console stream is None."""
    mock_stream = object()
    
    # Mock _get_windows_console_stream to return None
    monkeypatch.setattr("click._compat._get_windows_console_stream", lambda *args: None)
    
    # Mock _force_correct_text_writer to return our expected stream
    called_args = []
    def mock_force_writer(stream, encoding, errors, force_writable):
        called_args.append((stream, encoding, errors, force_writable))
        return mock_stream

    monkeypatch.setattr("click._compat._force_correct_text_writer", mock_force_writer)
    
    result = get_text_stdout(encoding="latin1", errors="replace")
    
    assert result is mock_stream
    assert len(called_args) == 1
    stream_arg, enc_arg, err_arg, force_w_arg = called_args[0]
    assert stream_arg is sys.stdout
    assert enc_arg == "latin1"
    assert err_arg == "replace"
    assert force_w_arg is True


def test_get_text_stdout_default_arguments(monkeypatch):
    """Test with default arguments (None for encoding and errors)."""
    mock_stream = object()
    
    monkeypatch.setattr("click._compat._get_windows_console_stream", lambda *args: None)
    
    called_args = []
    def mock_force_writer(stream, encoding, errors, force_writable):
        called_args.append((stream, encoding, errors, force_writable))
        return mock_stream

    monkeypatch.setattr("click._compat._force_correct_text_writer", mock_force_writer)
    
    result = get_text_stdout()
    
    assert result is mock_stream
    assert called_args[0] == (sys.stdout, None, None, True)
