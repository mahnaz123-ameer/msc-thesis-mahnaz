import pytest
from rich.scope import render_scope


def test_render_scope_basic():
    scope = {"b": 2, "a": 1, "__name__": "mod"}
    panel = render_scope(scope, title="My Scope")
    assert panel.title == "My Scope"
    table = panel.renderable
    assert table.row_count == 3


def test_render_scope_empty():
    panel = render_scope({})
    assert panel.title is None
    assert panel.renderable.row_count == 0


def test_render_scope_options():
    scope = {"z": [1, 2, 3, 4], "a": "hello world"}
    panel = render_scope(
        scope,
        sort_keys=False,
        indent_guides=True,
        max_length=2,
        max_string=5,
        max_depth=1,
        overflow="ellipsis",
    )
    assert panel.renderable.row_count == 2


def test_render_scope_invalid_scope_raises():
    with pytest.raises(AttributeError):
        render_scope(None)
