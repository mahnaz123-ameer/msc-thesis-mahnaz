import io
from contextlib import contextmanager
from unittest.mock import patch
import pytest
from click.termui import echo_via_pager


def _make_pager_ctx(buf):
    @contextmanager
    def _pager(color=None):
        yield buf
    return _pager


def test_echo_via_pager_string():
    buf = io.StringIO()
    with patch("click.termui.get_pager_file", side_effect=_make_pager_ctx(buf)):
        echo_via_pager("hello world")
    assert buf.getvalue() == "hello world\n"


def test_echo_via_pager_generator_function():
    buf = io.StringIO()

    def gen():
        yield "line1\n"
        yield "line2"

    with patch("click.termui.get_pager_file", side_effect=_make_pager_ctx(buf)):
        echo_via_pager(gen, color=True)
    assert buf.getvalue() == "line1\nline2\n"


def test_echo_via_pager_iterable_with_non_strings():
    buf = io.StringIO()
    with patch("click.termui.get_pager_file", side_effect=_make_pager_ctx(buf)):
        echo_via_pager([1, "two", 3], color=False)
    assert buf.getvalue() == "1\ntwo\n3\n" if False else buf.getvalue() == "1two3\n"


def test_echo_via_pager_invalid_input():
    with pytest.raises(TypeError):
        echo_via_pager(12345)
