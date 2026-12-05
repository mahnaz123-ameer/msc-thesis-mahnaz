import contextlib
import io

import pytest

import click._termui_impl as termui_impl
from click._termui_impl import get_pager_file


class _TrackingStream(io.StringIO):
    def __init__(self):
        super().__init__()
        self.flush_count = 0

    def flush(self):
        self.flush_count += 1
        super().flush()


def _install_fake_pager(monkeypatch, stream, color):
    calls = []

    @contextlib.contextmanager
    def fake_pager_contextmanager(color=None):
        calls.append(color)
        yield stream, color_value

    color_value = color
    monkeypatch.setattr(termui_impl, "_pager_contextmanager", fake_pager_contextmanager)
    return calls


def test_yields_writable_object(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, True)
    with get_pager_file(color=True) as f:
        assert hasattr(f, "write")


def test_plain_text_reaches_stream(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, True)
    with get_pager_file(color=True) as f:
        f.write("hello pager\n")
    assert stream.getvalue() == "hello pager\n"


def test_ansi_kept_when_color_enabled(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, True)
    with get_pager_file(color=True) as f:
        f.write("\x1b[31mred\x1b[0m")
    assert stream.getvalue() == "\x1b[31mred\x1b[0m"


def test_ansi_stripped_when_color_disabled(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, False)
    with get_pager_file(color=False) as f:
        f.write("\x1b[31mred\x1b[0m")
    assert stream.getvalue() == "red"


def test_ansi_stripped_when_strategy_has_no_color_opinion(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, None)
    with get_pager_file() as f:
        f.write("\x1b[1mbold\x1b[0m")
    assert stream.getvalue() == "bold"


def test_color_argument_is_forwarded(monkeypatch):
    stream = _TrackingStream()
    calls = _install_fake_pager(monkeypatch, stream, True)
    with get_pager_file(color=True):
        pass
    assert calls == [True]


def test_default_color_is_none(monkeypatch):
    stream = _TrackingStream()
    calls = _install_fake_pager(monkeypatch, stream, None)
    with get_pager_file():
        pass
    assert calls == [None]


def test_multiple_writes_are_concatenated(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, True)
    with get_pager_file(color=True) as f:
        f.write("a")
        f.write("b")
        f.write("c")
    assert stream.getvalue() == "abc"


def test_empty_output(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, True)
    with get_pager_file(color=True):
        pass
    assert stream.getvalue() == ""


def test_stream_is_flushed_on_exit(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, True)
    with get_pager_file(color=True) as f:
        f.write("data")
    assert stream.flush_count >= 1


def test_stream_not_closed_by_wrapper(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, True)
    with get_pager_file(color=True) as f:
        f.write("data")
    assert not stream.closed


def test_exception_propagates_and_still_flushes(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, True)
    with pytest.raises(RuntimeError, match="boom"):
        with get_pager_file(color=True) as f:
            f.write("partial")
            raise RuntimeError("boom")
    assert stream.flush_count >= 1
    assert "partial" in stream.getvalue()


def test_writing_non_string_raises(monkeypatch):
    stream = _TrackingStream()
    _install_fake_pager(monkeypatch, stream, True)
    with pytest.raises(TypeError):
        with get_pager_file(color=True) as f:
            f.write(123)
