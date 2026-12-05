import io
from unittest.mock import patch
import pytest
from click._compat import should_strip_ansi


class _FakeStreamWithColor:
    color = True


class _FakeTTYStream:
    def __init__(self, tty):
        self._tty = tty

    def isatty(self):
        return self._tty


def test_should_strip_ansi_explicit_color():
    assert should_strip_ansi(color=True) is False
    assert should_strip_ansi(color=False) is True


def test_should_strip_ansi_stream_has_color_attr():
    assert should_strip_ansi(stream=_FakeStreamWithColor(), color=None) is False


def test_should_strip_ansi_tty_and_non_tty():
    with patch("click._compat._is_jupyter_kernel_output", return_value=False):
        assert should_strip_ansi(stream=_FakeTTYStream(True), color=None) is False
        assert should_strip_ansi(stream=_FakeTTYStream(False), color=None) is True


def test_should_strip_ansi_jupyter_kernel_output():
    with patch("click._compat._is_jupyter_kernel_output", return_value=True):
        assert should_strip_ansi(stream=_FakeTTYStream(False), color=None) is False


def test_should_strip_ansi_default_stream_none():
    fake_stdin = io.StringIO()
    with patch("sys.stdin", fake_stdin), patch(
        "click._compat._is_jupyter_kernel_output", return_value=False
    ):
        assert should_strip_ansi(stream=None, color=None) is True
