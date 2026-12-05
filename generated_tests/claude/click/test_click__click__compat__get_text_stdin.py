import io
import sys

import pytest

from click._compat import get_text_stdin


def _make_stdin(data: bytes, encoding="utf-8", errors="strict"):
    buffer = io.BytesIO(data)
    return io.TextIOWrapper(buffer, encoding=encoding, errors=errors)


def test_returns_readable_stream(monkeypatch):
    monkeypatch.setattr(sys, "stdin", _make_stdin(b"abc"))
    result = get_text_stdin()
    assert result.readable()


def test_reads_text_from_stdin(monkeypatch):
    monkeypatch.setattr(sys, "stdin", _make_stdin(b"hello\nworld\n"))
    result = get_text_stdin()
    assert result.read() == "hello\nworld\n"


def test_readline(monkeypatch):
    monkeypatch.setattr(sys, "stdin", _make_stdin(b"first\nsecond\n"))
    result = get_text_stdin()
    assert result.readline() == "first\n"
    assert result.readline() == "second\n"


def test_reads_utf8_characters(monkeypatch):
    monkeypatch.setattr(sys, "stdin", _make_stdin("héllo ✓".encode("utf-8")))
    result = get_text_stdin()
    assert result.read() == "héllo ✓"


def test_explicit_encoding_is_used(monkeypatch):
    monkeypatch.setattr(sys, "stdin", _make_stdin(b"\xe9", encoding="utf-8"))
    result = get_text_stdin(encoding="latin-1")
    assert result.read() == "é"


def test_compatible_stream_is_reused(monkeypatch):
    stdin = _make_stdin(b"x", encoding="utf-8")
    monkeypatch.setattr(sys, "stdin", stdin)
    result = get_text_stdin(encoding="utf-8", errors="strict")
    assert result is stdin


def test_errors_replace_on_invalid_bytes(monkeypatch):
    monkeypatch.setattr(sys, "stdin", _make_stdin(b"a\xffb"))
    result = get_text_stdin(encoding="utf-8", errors="replace")
    assert result.read() == "a�b"


def test_empty_stdin(monkeypatch):
    monkeypatch.setattr(sys, "stdin", _make_stdin(b""))
    result = get_text_stdin()
    assert result.read() == ""


def test_string_io_stdin_without_buffer(monkeypatch):
    monkeypatch.setattr(sys, "stdin", io.StringIO("text only"))
    result = get_text_stdin()
    assert result.read() == "text only"


def test_unknown_encoding_raises_lookup_error(monkeypatch):
    monkeypatch.setattr(sys, "stdin", _make_stdin(b"abc"))
    with pytest.raises(LookupError):
        get_text_stdin(encoding="this-encoding-does-not-exist")


def test_strict_errors_raise_on_invalid_bytes(monkeypatch):
    monkeypatch.setattr(sys, "stdin", _make_stdin(b"\xff\xfe"))
    result = get_text_stdin(encoding="utf-8", errors="strict")
    with pytest.raises(UnicodeDecodeError):
        result.read()
