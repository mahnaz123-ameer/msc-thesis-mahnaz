import io

import pytest
from rich.console import Console
from rich.panel import Panel
from rich.scope import render_scope


def render(renderable, width=80):
    console = Console(file=io.StringIO(), width=width, color_system=None, force_terminal=False)
    console.print(renderable)
    return console.file.getvalue()


def test_returns_panel():
    assert isinstance(render_scope({"a": 1}), Panel)


def test_renders_keys_and_values():
    out = render(render_scope({"foo": 123, "bar": "baz"}))
    assert "foo" in out
    assert "123" in out
    assert "bar" in out
    assert "'baz'" in out


def test_title_rendered():
    out = render(render_scope({"a": 1}, title="locals"))
    assert "locals" in out


def test_title_set_on_panel():
    assert render_scope({"a": 1}, title="T").title == "T"


def test_empty_scope():
    panel = render_scope({})
    assert isinstance(panel, Panel)
    render(panel)


def test_sorted_keys_alphabetical():
    out = render(render_scope({"zeta": 1, "alpha": 2}))
    assert out.index("alpha") < out.index("zeta")


def test_dunder_keys_first():
    out = render(render_scope({"aaa": 1, "__name__": "x"}))
    assert out.index("__name__") < out.index("aaa")


def test_sort_case_insensitive():
    out = render(render_scope({"Banana": 1, "apple": 2}))
    assert out.index("apple") < out.index("Banana")


def test_unsorted_keeps_insertion_order():
    out = render(render_scope({"zeta": 1, "alpha": 2}, sort_keys=False))
    assert out.index("zeta") < out.index("alpha")


def test_equals_sign_present():
    assert "=" in render(render_scope({"x": 1}))


def test_max_length_abbreviates():
    out = render(render_scope({"data": list(range(100))}, max_length=3))
    assert "... +97" in out


def test_max_string_truncates():
    out = render(render_scope({"s": "a" * 50}, max_string=5))
    assert "+45" in out


def test_nested_values():
    out = render(render_scope({"d": {"k": [1, 2]}}))
    assert "'k'" in out


def test_non_mapping_raises():
    with pytest.raises(AttributeError):
        render_scope([1, 2, 3])
