import io
import sys
from unittest.mock import MagicMock, sentinel

import pytest

from click._compat import get_text_stderr


def test_returns_windows_console_stream_when_available(monkeypatch):
    import click._compat as compat

    fake_stream = object()
    get_windows_console_stream = MagicMock(return_value=fake_stream)
    force_correct_text_writer = MagicMock()
    monkeypatch.setattr(compat, "_get_windows_console_stream", get_windows_console_stream)
    monkeypatch.setattr(compat, "_force_correct_text_writer", force_correct_text_writer)

    result = get_text_stderr()

    assert result is fake_stream
    get_windows_console_stream.assert_called_once_with(sys.stderr, None, None)
    force_correct_text_writer.assert_not_called()


def test_falls_back_to_force_correct_text_writer_when_no_console_stream(monkeypatch):
    import click._compat as compat

    sentinel_result = object()
    get_windows_console_stream = MagicMock(return_value=None)
    force_correct_text_writer = MagicMock(return_value=sentinel_result)
    monkeypatch.setattr(compat, "_get_windows_console_stream", get_windows_console_stream)
    monkeypatch.setattr(compat, "_force_correct_text_writer", force_correct_text_writer)

    result = get_text_stderr()

    assert result is sentinel_result
    get_windows_console_stream.assert_called_once_with(sys.stderr, None, None)
    force_correct_text_writer.assert_called_once_with(
        sys.stderr, None, None, force_writable=True
    )


def test_passes_explicit_encoding_and_errors(monkeypatch):
    import click._compat as compat

    sentinel_result = object()
    get_windows_console_stream = MagicMock(return_value=None)
    force_correct_text_writer = MagicMock(return_value=sentinel_result)
    monkeypatch.setattr(compat, "_get_windows_console_stream", get_windows_console_stream)
    monkeypatch.setattr(compat, "_force_correct_text_writer", force_correct_text_writer)

    result = get_text_stderr(encoding="utf-16", errors="ignore")

    assert result is sentinel_result
    get_windows_console_stream.assert_called_once_with(sys.stderr, "utf-16", "ignore")
    force_correct_text_writer.assert_called_once_with(
        sys.stderr, "utf-16", "ignore", force_writable=True
    )


def test_passes_encoding_and_errors_to_windows_console_stream(monkeypatch):
    import click._compat as compat

    fake_stream = object()
    get_windows_console_stream = MagicMock(return_value=fake_stream)
    force_correct_text_writer = MagicMock()
    monkeypatch.setattr(compat, "_get_windows_console_stream", get_windows_console_stream)
    monkeypatch.setattr(compat, "_force_correct_text_writer", force_correct_text_writer)

    result = get_text_stderr(encoding="latin-1", errors="strict")

    assert result is fake_stream
    get_windows_console_stream.assert_called_once_with(sys.stderr, "latin-1", "strict")
    force_correct_text_writer.assert_not_called()


def test_forwards_empty_string_encoding_and_errors(monkeypatch):
    import click._compat as compat

    sentinel_result = object()
    get_windows_console_stream = MagicMock(return_value=None)
    force_correct_text_writer = MagicMock(return_value=sentinel_result)
    monkeypatch.setattr(compat, "_get_windows_console_stream", get_windows_console_stream)
    monkeypatch.setattr(compat, "_force_correct_text_writer", force_correct_text_writer)

    result = get_text_stderr(encoding="", errors="")

    assert result is sentinel_result
    get_windows_console_stream.assert_called_once_with(sys.stderr, "", "")
    force_correct_text_writer.assert_called_once_with(
        sys.stderr, "", "", force_writable=True
    )


def test_forwards_unusual_error_handler_name(monkeypatch):
    import click._compat as compat

    sentinel_result = object()
    get_windows_console_stream = MagicMock(return_value=None)
    force_correct_text_writer = MagicMock(return_value=sentinel_result)
    monkeypatch.setattr(compat, "_get_windows_console_stream", get_windows_console_stream)
    monkeypatch.setattr(compat, "_force_correct_text_writer", force_correct_text_writer)

    result = get_text_stderr(errors="replace")

    assert result is sentinel_result
    force_correct_text_writer.assert_called_once_with(
        sys.stderr, None, "replace", force_writable=True
    )


def test_invalid_encoding_raises_lookup_error(monkeypatch):
    import click._compat as compat

    buf = io.BytesIO()
    fake_stderr = io.TextIOWrapper(buf, encoding="utf-8")
    monkeypatch.setattr(compat.sys, "stderr", fake_stderr)
    monkeypatch.setattr(compat, "_get_windows_console_stream", lambda *args, **kwargs: None)

    with pytest.raises(LookupError):
        get_text_stderr(encoding="definitely-not-a-real-encoding")


def test_returns_writable_text_stream_for_text_stderr(monkeypatch):
    import click._compat as compat

    buf = io.BytesIO()
    fake_stderr = io.TextIOWrapper(buf, encoding="utf-8")
    monkeypatch.setattr(compat.sys, "stderr", fake_stderr)
    monkeypatch.setattr(compat, "_get_windows_console_stream", lambda *args, **kwargs: None)

    result = get_text_stderr()

    assert hasattr(result, "write")
    result.write("hello")
    result.flush()
    assert b"hello" in buf.getvalue()


def test_returns_text_stream_when_stderr_is_binary(monkeypatch):
    import click._compat as compat

    buf = io.BytesIO()
    monkeypatch.setattr(compat.sys, "stderr", buf)
    monkeypatch.setattr(compat, "_get_windows_console_stream", lambda *args, **kwargs: None)

    result = get_text_stderr(encoding="utf-8", errors="strict")

    assert hasattr(result, "write")
    result.write(" café")
    result.flush()
    assert buf.getvalue() == " café".encode("utf-8")


def test_uses_provided_encoding_when_wrapping_binary_stderr(monkeypatch):
    import click._compat as compat

    buf = io.BytesIO()
    monkeypatch.setattr(compat.sys, "stderr", buf)
    monkeypatch.setattr(compat, "_get_windows_console_stream", lambda *args, **kwargs: None)

    result = get_text_stderr(encoding="utf-16", errors="strict")

    result.write("hi")
    result.flush()
    # UTF-16 encoded "hi" includes BOM or byte pairs depending on stream; just ensure it's not utf-8 plain
    assert buf.getvalue() == "hi".encode("utf-16")
