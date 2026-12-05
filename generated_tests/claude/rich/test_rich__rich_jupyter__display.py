import sys
import types

import pytest

from rich.jupyter import display
from rich.segment import Segment
from rich.style import Style


@pytest.fixture
def fake_ipython(monkeypatch):
    shown = []
    ipython = types.ModuleType("IPython")
    ipython_display = types.ModuleType("IPython.display")
    ipython_display.display = lambda obj: shown.append(obj)
    ipython.display = ipython_display
    monkeypatch.setitem(sys.modules, "IPython", ipython)
    monkeypatch.setitem(sys.modules, "IPython.display", ipython_display)
    return shown


def test_displays_one_renderable(fake_ipython):
    display([Segment("hello")], "hello")
    assert len(fake_ipython) == 1


def test_renderable_holds_text(fake_ipython):
    display([Segment("hello")], "plain text")
    assert fake_ipython[0].text == "plain text"


def test_html_contains_segment_text(fake_ipython):
    display([Segment("hello"), Segment(" world")], "hello world")
    html = fake_ipython[0].html
    assert "hello" in html
    assert "world" in html


def test_html_escapes_special_characters(fake_ipython):
    display([Segment("<b>&</b>")], "<b>&</b>")
    html = fake_ipython[0].html
    assert "&lt;b&gt;" in html
    assert "&amp;" in html


def test_styled_segment_produces_style(fake_ipython):
    display([Segment("bold", Style(bold=True))], "bold")
    assert "bold" in fake_ipython[0].html
    assert "font-weight" in fake_ipython[0].html


def test_empty_segments(fake_ipython):
    display([], "")
    assert len(fake_ipython) == 1
    assert fake_ipython[0].text == ""


def test_returns_none(fake_ipython):
    assert display([Segment("x")], "x") is None


def test_missing_ipython_is_silently_ignored(monkeypatch):
    monkeypatch.setitem(sys.modules, "IPython", None)
    monkeypatch.setitem(sys.modules, "IPython.display", None)
    assert display([Segment("x")], "x") is None


def test_non_iterable_segments_raise_type_error(fake_ipython):
    with pytest.raises(TypeError):
        display(None, "x")
