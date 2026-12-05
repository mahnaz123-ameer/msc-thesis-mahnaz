import contextlib
import io

import pytest

import click
import click._termui_impl as termui_impl
from click.termui import get_pager_file


@pytest.fixture
def fake_impl(monkeypatch):
    calls = []
    stream = io.StringIO()

    @contextlib.contextmanager
    def fake_get_pager_file(color=None):
        calls.append(color)
        yield stream

    monkeypatch.setattr(termui_impl, "get_pager_file", fake_get_pager_file)
    return calls, stream


def test_returns_context_manager(fake_impl):
    cm = get_pager_file(color=True)
    assert hasattr(cm, "__enter__")
    assert hasattr(cm, "__exit__")


def test_yields_writable_stream(fake_impl):
    calls, stream = fake_impl
    with get_pager_file(color=True) as f:
        f.write("hello")
    assert stream.getvalue() == "hello"


def test_color_true_forwarded(fake_impl):
    calls, _ = fake_impl
    with get_pager_file(color=True):
        pass
    assert calls == [True]


def test_color_false_forwarded(fake_impl):
    calls, _ = fake_impl
    with get_pager_file(color=False):
        pass
    assert calls == [False]


def test_color_none_without_context_stays_none(fake_impl):
    calls, _ = fake_impl
    with get_pager_file():
        pass
    assert calls == [None]


def test_color_none_resolved_from_context(fake_impl):
    calls, _ = fake_impl
    ctx = click.Context(click.Command("x"), color=True)
    with ctx:
        with get_pager_file():
            pass
    assert calls == [True]


def test_explicit_color_overrides_context(fake_impl):
    calls, _ = fake_impl
    ctx = click.Context(click.Command("x"), color=True)
    with ctx:
        with get_pager_file(color=False):
            pass
    assert calls == [False]


def test_exception_inside_block_propagates(fake_impl):
    with pytest.raises(ValueError):
        with get_pager_file(color=True):
            raise ValueError("bad")


def test_real_implementation_with_cat_disabled(monkeypatch):
    # Force the "no pager" path by making stdout a non-tty buffer.
    out = io.StringIO()
    monkeypatch.setattr("sys.stdout", out)
    monkeypatch.setenv("PAGER", "")
    monkeypatch.setenv("TERM", "dumb")
    with get_pager_file(color=False) as f:
        f.write("\x1b[31mtext\x1b[0m")
    assert "text" in out.getvalue()
    assert "\x1b[31m" not in out.getvalue()


def test_positional_extra_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_pager_file(True, "extra")
