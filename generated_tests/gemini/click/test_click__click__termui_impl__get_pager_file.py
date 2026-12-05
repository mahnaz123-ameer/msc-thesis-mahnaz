import contextlib
import typing as t
import pytest

from click._termui_impl import get_pager_file


class DummyStream:
    def __init__(self):
        self.written = []
        self.flushed = False

    def write(self, data):
        self.written.append(data)

    def flush(self):
        self.flushed = True


@pytest.fixture
def mock_pager_context(monkeypatch):
    """Fixture to mock _pager_contextmanager used by get_pager_file."""
    stream = DummyStream()
    called_with = {}

    @contextlib.contextmanager
    def fake_pager_contextmanager(color=None):
        called_with["color"] = color
        yield stream, color

    monkeypatch.setattr("click._termui_impl._pager_contextmanager", fake_pager_contextmanager)
    return stream, called_with


def test_get_pager_file_normal(mock_pager_context):
    stream, called_with = mock_pager_context

    with get_pager_file(color=True) as pager:
        assert called_with["color"] is True
        pager.write("hello")
        pager.flush()

    assert stream.written == ["hello"]
    assert stream.flushed is True


def test_get_pager_file_edge_case_none_color(mock_pager_context):
    stream, called_with = mock_pager_context

    with get_pager_file(color=None) as pager:
        assert called_with["color"] is None
        # When color is None/False, bool(color) evaluates to False in _PagerWriter
        pager.write("\x1b[31mred\x1b[0m")

    # _PagerWriter strips ANSI codes if color is falsy
    assert stream.written == ["red"]
    assert stream.flushed is True


def test_get_pager_file_invalid_inputs(mock_pager_context):
    # Passing an unexpected type or value for color (though type hint says bool | None,
    # Python at runtime might accept other things depending on _pager_contextmanager).
    # Let's verify string or invalid objects are passed through safely.
    stream, called_with = mock_pager_context

    with get_pager_file(color="invalid_color_type") as pager:
        assert called_with["color"] == "invalid_color_type"
        pager.write("test")

    assert stream.written == ["test"]
    assert stream.flushed is True
