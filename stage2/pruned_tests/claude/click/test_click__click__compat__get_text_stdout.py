import io
import sys

import pytest

from click._compat import get_text_stdout


def _make_text_stream(encoding="utf-8", errors="strict"):
    buffer = io.BytesIO()
    stream = io.TextIOWrapper(buffer, encoding=encoding, errors=errors)
    return stream, buffer


def test_returns_writable_stream(monkeypatch):
    stream, _ = _make_text_stream()
    monkeypatch.setattr(sys, "stdout", stream)
    result = get_text_stdout()
    assert result.writable()


def test_writes_reach_underlying_buffer(monkeypatch):
    stream, buffer = _make_text_stream()
    monkeypatch.setattr(sys, "stdout", stream)
    result = get_text_stdout()
    result.write("hello\n")
    result.flush()
    stream.flush()
    assert buffer.getvalue() == b"hello\n"


def test_unicode_text_written_as_utf8(monkeypatch):
    stream, buffer = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stdout", stream)
    result = get_text_stdout()
    result.write("ñ ✓")
    result.flush()
    stream.flush()
    assert buffer.getvalue() == "ñ ✓".encode("utf-8")


def test_explicit_encoding(monkeypatch):
    stream, buffer = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stdout", stream)
    result = get_text_stdout(encoding="latin-1")
    result.write("é")
    result.flush()
    assert buffer.getvalue() == b"\xe9"


def test_compatible_stream_is_returned_unchanged(monkeypatch):
    stream, _ = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stdout", stream)
    assert get_text_stdout(encoding="utf-8", errors="strict") is stream


def test_errors_replace(monkeypatch):
    stream, buffer = _make_text_stream("utf-8")
    monkeypatch.setattr(sys, "stdout", stream)
    result = get_text_stdout(encoding="ascii", errors="replace")
    result.write("xé")
    result.flush()
    assert buffer.getvalue() == b"x?"


def test_string_io_stdout(monkeypatch):
    fake = io.StringIO()
    monkeypatch.setattr(sys, "stdout", fake)
    result = get_text_stdout()
    result.write("abc")
    assert fake.getvalue() == "abc"


def test_does_not_write_to_stderr(monkeypatch):
    out_stream, out_buffer = _make_text_stream()
    err_stream, err_buffer = _make_text_stream()
    monkeypatch.setattr(sys, "stdout", out_stream)
    monkeypatch.setattr(sys, "stderr", err_stream)
    result = get_text_stdout()
    result.write("out")
    result.flush()
    out_stream.flush()
    err_stream.flush()
    assert out_buffer.getvalue() == b"out"
    assert err_buffer.getvalue() == b""


def test_unknown_encoding_raises(monkeypatch):
    stream, _ = _make_text_stream()
    monkeypatch.setattr(sys, "stdout", stream)
    with pytest.raises(LookupError):
        get_text_stdout(encoding="no-such-encoding-xyz")


def test_strict_errors_raise_on_unencodable(monkeypatch):
    stream, _ = _make_text_stream()
    monkeypatch.setattr(sys, "stdout", stream)
    result = get_text_stdout(encoding="ascii", errors="strict")
    with pytest.raises(UnicodeEncodeError):
        result.write("é")
        result.flush()
