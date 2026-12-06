import io
import sys

import pytest

from click._compat import get_text_stderr


def _make_text_stream(encoding="utf-8", errors="strict"):
    buffer = io.BytesIO()
    stream = io.TextIOWrapper(buffer, encoding=encoding, errors=errors)
    return stream, buffer


def test_returns_writable_text_stream(monkeypatch):
    stream, _ = _make_text_stream()
    monkeypatch.setattr(sys, "stderr", stream)
    result = get_text_stderr()
    assert hasattr(result, "write")
    assert result.writable()


def test_writes_reach_underlying_stderr_buffer(monkeypatch):
    stream, buffer = _make_text_stream()
    monkeypatch.setattr(sys, "stderr", stream)
    result = get_text_stderr()
    result.write("hello error")
    result.flush()
    stream.flush()
    assert buffer.getvalue() == b"hello error"


def test_utf8_text_is_encoded_correctly(monkeypatch):
    stream, buffer = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stderr", stream)
    result = get_text_stderr()
    result.write("héllo ✓")
    result.flush()
    stream.flush()
    assert buffer.getvalue() == "héllo ✓".encode("utf-8")


def test_explicit_encoding_is_used(monkeypatch):
    stream, buffer = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stderr", stream)
    result = get_text_stderr(encoding="latin-1")
    result.write("é")
    result.flush()
    assert buffer.getvalue() == b"\xe9"


def test_compatible_stream_is_reused(monkeypatch):
    stream, _ = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stderr", stream)
    result = get_text_stderr(encoding="utf-8", errors="strict")
    assert result is stream


def test_errors_replace_is_applied(monkeypatch):
    stream, buffer = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stderr", stream)
    result = get_text_stderr(encoding="ascii", errors="replace")
    result.write("aé")
    result.flush()
    assert buffer.getvalue() == b"a?"


def test_string_io_stderr_without_buffer(monkeypatch):
    fake = io.StringIO()
    monkeypatch.setattr(sys, "stderr", fake)
    result = get_text_stderr()
    result.write("plain text")
    assert fake.getvalue() == "plain text"


def test_empty_write(monkeypatch):
    stream, buffer = _make_text_stream()
    monkeypatch.setattr(sys, "stderr", stream)
    result = get_text_stderr()
    result.write("")
    result.flush()
    assert buffer.getvalue() == b""


def test_does_not_write_to_stdout(monkeypatch):
    err_stream, err_buffer = _make_text_stream()
    out_stream, out_buffer = _make_text_stream()
    monkeypatch.setattr(sys, "stderr", err_stream)
    monkeypatch.setattr(sys, "stdout", out_stream)
    result = get_text_stderr()
    result.write("only stderr")
    result.flush()
    err_stream.flush()
    out_stream.flush()
    assert err_buffer.getvalue() == b"only stderr"
    assert out_buffer.getvalue() == b""


def test_unknown_encoding_raises_lookup_error(monkeypatch):
    stream, _ = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stderr", stream)
    with pytest.raises(LookupError):
        get_text_stderr(encoding="this-encoding-does-not-exist")


def test_strict_errors_raise_on_unencodable(monkeypatch):
    stream, _ = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stderr", stream)
    result = get_text_stderr(encoding="ascii", errors="strict")
    with pytest.raises(UnicodeEncodeError):
        result.write("é")
        result.flush()
