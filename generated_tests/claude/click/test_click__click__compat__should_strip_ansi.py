import io
import sys

import pytest

from click._compat import should_strip_ansi


class TTYStream(io.StringIO):
    def isatty(self):
        return True


class NonTTYStream(io.StringIO):
    def isatty(self):
        return False


def test_color_true_never_strips():
    assert should_strip_ansi(io.StringIO(), color=True) is False


def test_color_false_always_strips():
    assert should_strip_ansi(TTYStream(), color=False) is True


def test_color_true_with_none_stream():
    assert should_strip_ansi(None, color=True) is False


def test_color_false_with_none_stream():
    assert should_strip_ansi(None, color=False) is True


def test_non_tty_stream_strips():
    assert should_strip_ansi(NonTTYStream()) is True


def test_stringio_strips():
    assert should_strip_ansi(io.StringIO()) is True


def test_tty_stream_does_not_strip():
    assert should_strip_ansi(TTYStream()) is False


def test_stream_with_color_attribute_returns_false():
    s = NonTTYStream()
    s.color = True
    assert should_strip_ansi(s) is False


def test_stream_with_color_attribute_false_value_still_false():
    s = NonTTYStream()
    s.color = False
    assert should_strip_ansi(s) is False


def test_color_overrides_color_attribute():
    s = NonTTYStream()
    s.color = True
    assert should_strip_ansi(s, color=False) is True


def test_none_stream_uses_stdin_tty(monkeypatch):
    monkeypatch.setattr(sys, "stdin", TTYStream())
    assert should_strip_ansi() is False


def test_none_stream_uses_stdin_non_tty(monkeypatch):
    monkeypatch.setattr(sys, "stdin", NonTTYStream())
    assert should_strip_ansi() is True


def test_stream_without_isatty_strips():
    class Bare:
        def write(self, s):
            pass

    assert should_strip_ansi(Bare()) is True


def test_returns_bool():
    assert isinstance(should_strip_ansi(io.StringIO()), bool)
    assert isinstance(should_strip_ansi(None, color=True), bool)
